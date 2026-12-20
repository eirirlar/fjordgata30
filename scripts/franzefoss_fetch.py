# /// script
# requires-python = ">=3.11"
# dependencies = ["requests", "beautifulsoup4"]
# ///
"""Fetch waste deliveries for Fjordgata 30 from the Franzefoss customer portal (read only).

Login goes through Azure AD B2C (local account). Credentials are read from the
environment variables FRANZEFOSS_USER and FRANZEFOSS_PASS and are never printed
or stored. Session cookies are kept in memory only (one login per run).

The waste data comes from the embedded Power BI report "Avfallsrapport": the
script reads the embed token from the report page and runs read-only semantic
queries (explore/querydata) against the report's dataset.

The order lines include the portal's own CO2 figures (OrderLine_CO2Emission and
OrderLine_CO2Gain, tonnes CO2e). The emission factors behind them (FGJ
CO2EmissionFactor) and the vehicle driveline (FGJ Vehicle, without registration
number) are fetched for the items and vehicles on the site's order lines. Cost
fields are not fetched.

Outputs:
    prosjektering/ombruk/avfall/portal/franzefoss_ordrelinjer.json  raw order lines, factors, vehicles
    prosjektering/ombruk/avfall/franzefoss.csv                     one row per weighing (kg, kg CO2e)
    prosjektering/ombruk/avfall/franzefoss_transport.csv           container trips with transport CO2

Usage (from project root):
    uv run scripts/franzefoss_fetch.py             # log in, fetch, build CSV
    uv run scripts/franzefoss_fetch.py --offline   # rebuild CSV from saved raw data
    uv run scripts/franzefoss_fetch.py --dump-model [--temp-dir DIR]  # debug: model/schema
"""

from __future__ import annotations

import argparse
import base64
import csv
import datetime as dt
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

import requests
from bs4 import BeautifulSoup

BASE = "https://kundeportal.franzefoss.no"
B2C = "https://azureb2cfranzefossportal.b2clogin.com"
TEMP_DIR = Path("temp/franzefoss")
PORTAL_DIR = Path("prosjektering/ombruk/avfall/portal")
PAUSE_S = 1.5
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) portal-export-script"


def set_temp_dir(path: Path) -> None:
    global TEMP_DIR
    TEMP_DIR = path


def pause() -> None:
    time.sleep(PAUSE_S)


def is_logged_in(s: requests.Session) -> bool:
    r = s.get(BASE + "/Gjenvinning/", timeout=60)
    pause()
    return r.ok and "Account/Login/ExternalLogin" not in r.text


def login(s: requests.Session) -> None:
    user = os.environ.get("FRANZEFOSS_USER")
    pwd = os.environ.get("FRANZEFOSS_PASS")
    if not user or not pwd:
        sys.exit("FRANZEFOSS_USER / FRANZEFOSS_PASS not set")
    start = (
        BASE
        + "/Account/Login/ExternalLogin?returnUrl=%2FGjenvinning%2F&provider="
        + "https%3A%2F%2Fazureb2cfranzefossportal.b2clogin.com%2Ftfp%2F"
        + "c59d7c1d-3709-4285-a49a-bc375351df8a%2Fb2c_1_signinffospowerpages%2Fv2.0%2F"
    )
    r = s.get(start, timeout=60)  # follows redirect to B2C sign-in page
    pause()
    m = re.search(r"var SETTINGS = (\{.*?\});", r.text, re.S)
    if not m:
        sys.exit("B2C settings not found on sign-in page")
    settings_txt = m.group(1)
    csrf = re.search(r'"csrf":"([^"]+)"', settings_txt).group(1)
    trans_id = re.search(r'"transId":"([^"]+)"', settings_txt).group(1)
    tenant = re.search(r'"tenant":"([^"]+)"', settings_txt).group(1)
    policy = re.search(r'"policy":"([^"]+)"', settings_txt).group(1)

    r = s.post(
        f"{B2C}{tenant}/SelfAsserted",
        params={"tx": trans_id, "p": policy},
        data={"request_type": "RESPONSE", "email": user, "password": pwd},
        headers={"X-CSRF-TOKEN": csrf, "X-Requested-With": "XMLHttpRequest"},
        timeout=60,
    )
    pause()
    try:
        status = r.json().get("status")
    except ValueError:
        status = None
    if status != "200":
        # message from B2C does not contain credentials
        msg = ""
        try:
            msg = r.json().get("message", "")
        except ValueError:
            pass
        sys.exit(f"Login rejected by B2C (status {status}): {msg}")

    r = s.get(
        f"{B2C}{tenant}/api/CombinedSigninAndSignup/confirmed",
        params={"rememberMe": "false", "csrf_token": csrf, "tx": trans_id, "p": policy},
        timeout=60,
    )
    pause()
    soup = BeautifulSoup(r.text, "html.parser")
    form = soup.find("form")
    if form is None:
        sys.exit("No form_post response from B2C after sign-in")
    action = form.get("action")
    fields = {i.get("name"): i.get("value", "") for i in form.find_all("input") if i.get("name")}
    r = s.post(action, data=fields, timeout=60)
    pause()
    if not is_logged_in(s):
        sys.exit("Portal did not accept the B2C response")
    print("Logged in")


def session() -> requests.Session:
    s = requests.Session()
    s.headers["User-Agent"] = UA
    login(s)
    return s


REPORT_PAGE = "/Gjenvinning/avfallsrapport1/"


class PowerBI:
    """Read-only access to the embedded Power BI report via its embed token."""

    def __init__(self, s: requests.Session):
        r = s.get(BASE + REPORT_PAGE, timeout=60)
        pause()
        m = re.search(r'embedConfig="([^"]+)"', r.text)
        if not m:
            sys.exit("No Power BI embed config on report page")
        raw = m.group(1)
        cfg = json.loads(base64.b64decode(raw + "=" * (-len(raw) % 4)).decode("utf-8"))
        self.report_id = cfg["Id"]
        embed_url = cfg["EmbedUrl"]
        qs = parse_qs(urlparse(embed_url).query)
        conf = json.loads(base64.b64decode(unquote(qs["config"][0])).decode("utf-8"))
        cluster = conf["clusterUrl"]
        self.api = cluster.rstrip("/")
        self.group_id = qs.get("groupId", [""])[0]
        self.http = requests.Session()
        self.http.headers.update(
            {
                "User-Agent": UA,
                "Authorization": "EmbedToken " + cfg["EmbedToken"]["token"],
                "Content-Type": "application/json;charset=UTF-8",
                "Accept": "application/json",
            }
        )
        self.model_id = None
        self.dataset_id = None
        self.exploration = None

    def load_model(self) -> dict:
        r = self.http.get(
            f"{self.api}/explore/reports/{self.report_id}/modelsAndExploration",
            params={"preferReadOnlySession": "true"},
            timeout=60,
        )
        pause()
        r.raise_for_status()
        data = r.json()
        model = data["models"][0]
        self.model_id = model["id"]
        self.dataset_id = model.get("dbName")
        self.exploration = data["exploration"]
        return data

    def schema(self) -> dict:
        r = self.http.post(
            f"{self.api}/explore/conceptualschema",
            json={"modelIds": [self.model_id], "userPreferredLocale": "nb-NO"},
            timeout=60,
        )
        pause()
        r.raise_for_status()
        return r.json()

    def query(self, semantic_query: dict, binding: dict) -> dict:
        body = {
            "version": "1.0.0",
            "queries": [
                {
                    "Query": {
                        "Commands": [
                            {
                                "SemanticQueryDataShapeCommand": {
                                    "Query": semantic_query,
                                    "Binding": binding,
                                }
                            }
                        ]
                    },
                    "QueryId": "",
                    "ApplicationContext": {
                        "DatasetId": self.dataset_id,
                        "Sources": [{"ReportId": self.report_id}],
                    },
                }
            ],
            "cancelQueries": [],
            "modelId": self.model_id,
        }
        r = self.http.post(
            f"{self.api}/explore/querydata", params={"synchronous": "true"}, json=body, timeout=120
        )
        pause()
        r.raise_for_status()
        return json.loads(r.content.decode("utf-8-sig"))


def decode_dsr(result: dict) -> list[dict]:
    """Decode the compressed Power BI DSR data shape into a list of row dicts."""
    data = result["results"][0]["result"]["data"]
    ds = data["dsr"]["DS"][0]
    if "odata.error" in data or ds.get("odata.error"):
        sys.exit("Power BI query error")
    dicts = ds.get("ValueDicts", {})
    rows_raw = ds["PH"][0].get("DM0", [])
    if not rows_raw:
        return []
    schema = rows_raw[0]["S"]
    names = [c["N"] for c in schema]
    rows: list[dict] = []
    prev: list = [None] * len(schema)
    for raw in rows_raw:
        repeat = raw.get("R", 0)
        nulls = raw.get("Ø", 0)
        vals = iter(raw.get("C", []))
        cur = []
        for i, col in enumerate(schema):
            if repeat & (1 << i):
                cur.append(prev[i])
            elif nulls & (1 << i):
                cur.append(None)
            else:
                v = next(vals)
                if "DN" in col and isinstance(v, int):
                    v = dicts[col["DN"]][v]
                cur.append(v)
        prev = cur
        rows.append(dict(zip(names, cur)))
    if ds.get("RT") or ds.get("IC") is False:
        print("WARNING: result may be truncated (restart token present)")
    return rows


# Columns fetched per order line: (entity alias, property, output key)
ORDER_COLUMNS = [
    ("o", "OrderLine_ID"),
    ("o", "Order_ID"),
    ("o", "Order_Name"),
    ("o", "OrderDate"),
    ("o", "ItemHandlingDate"),
    ("o", "WeighingOutDate"),
    ("o", "InvoiceDate"),
    ("o", "InvoiceID"),
    ("o", "IsInvoiced_ID"),
    ("o", "OrderLineStatus_Name"),
    ("o", "OrderStatus_Name"),
    ("o", "OrderLineDirection_Name"),
    ("o", "Item_ID"),
    ("o", "OrderUnitMoU"),
    ("o", "ItemHandlingCode_Name"),
    ("o", "DeliveryAddress"),
    ("o", "CustomerPickupDepartment_Name"),
    ("o", "Contract_Name"),
    ("o", "OrderNotes"),
    ("o", "ScaleIT_WeighingSlip_ID"),
    ("o", "ExternalWeighingSlip"),
    ("o", "EWCCode_ID"),
    ("o", "WasteDeclarationNumber"),
    ("o", "FGJDumpLocation"),
    ("o", "OrderLine_CO2Emission"),
    ("o", "OrderLine_CO2Gain"),
    ("o", "Vehicle_ID"),
    ("o", "VehicleType_ID"),
    ("i", "Item_Name"),
    ("i", "ItemGroup_ID"),
    ("i", "ItemGroup_Name"),
    ("i", "ItemSortingCode_ID"),
    ("i", "ItemSortingCode_Name"),
    ("i", "ItemWasteCode_ID"),
    ("i", "ItemWasteCode_Name"),
    ("i", "ItemWasteMaterial_ID"),
    ("i", "ItemWasteMaterial_Name"),
    ("i", "ItemCategory_Name"),
    ("c", "Customer_ID"),
    ("c", "Customer_Name"),
]
ORDER_MEASURES = [("o", "OrderLine Qty")]


def fetch_order_lines(pbi: PowerBI) -> list[dict]:
    frm = [
        {"Name": "o", "Entity": "FGJ Order", "Type": 0},
        {"Name": "i", "Entity": "FGJ Items", "Type": 0},
        {"Name": "c", "Entity": "FGJ Customer", "Type": 0},
    ]
    return fetch_table(pbi, frm, ORDER_COLUMNS, ORDER_MEASURES)


# Emission factors behind the portal's climate account ("Klimaregnskap").
# The table has one row per item, vehicle and day; Transdate is left out so the
# query returns distinct factor combinations only.
FACTOR_COLUMNS = [
    ("f", "Item_ID"),
    ("f", "WasteManagementCode_ID"),
    ("f", "Vehicle_ID"),
    ("f", "CO2_EmissionFactor"),
    ("f", "CO2_Gain"),
]
# Vehicle type and driveline (registration number is not fetched)
VEHICLE_COLUMNS = [
    ("v", "Vehicle_ID"),
    ("v", "VehicleType_ID"),
    ("v", "Vehicle_Name"),
    ("v", "VehicleDriveline"),
    ("v", "VehicleEuroClass"),
]


def in_filter(src: str, prop: str, values: list[str]) -> list[dict]:
    return [
        {
            "Condition": {
                "In": {
                    "Expressions": [
                        {"Column": {"Expression": {"SourceRef": {"Source": src}}, "Property": prop}}
                    ],
                    "Values": [[{"Literal": {"Value": "'" + v.replace("'", "''") + "'"}}] for v in values],
                }
            }
        }
    ]


def fetch_optional(label: str, fn) -> list[dict] | None:
    """Run an extra read-only query; a failure is reported but does not stop the run."""
    try:
        return fn()
    except (requests.RequestException, KeyError, IndexError, ValueError, SystemExit) as e:
        print(f"WARNING: {label} not fetched ({type(e).__name__})")
        return None


def fetch_factors(pbi: PowerBI, item_ids: list[str]) -> list[dict]:
    frm = [{"Name": "f", "Entity": "FGJ CO2EmissionFactor", "Type": 0}]
    return fetch_table(pbi, frm, FACTOR_COLUMNS, [], in_filter("f", "Item_ID", item_ids))


def keep_own_vehicles(factors: list[dict] | None, vehicle_ids: list[str]) -> list[dict] | None:
    """Transport factors exist per vehicle; keep only vehicles used on the site's order lines."""
    if factors is None:
        return None
    return [f for f in factors if not f.get("Vehicle_ID") or str(f["Vehicle_ID"]) in vehicle_ids]


def fetch_vehicles(pbi: PowerBI, vehicle_ids: list[str]) -> list[dict]:
    frm = [{"Name": "v", "Entity": "FGJ Vehicle", "Type": 0}]
    return fetch_table(pbi, frm, VEHICLE_COLUMNS, [], in_filter("v", "Vehicle_ID", vehicle_ids))


def fetch_table(
    pbi: PowerBI, frm: list[dict], columns: list, measures: list, where: list | None = None
) -> list[dict]:
    select = []
    keys = []
    for src, prop in columns:
        select.append(
            {
                "Column": {"Expression": {"SourceRef": {"Source": src}}, "Property": prop},
                "Name": f"{src}.{prop}",
            }
        )
        keys.append(prop)
    for src, prop in measures:
        select.append(
            {
                "Measure": {"Expression": {"SourceRef": {"Source": src}}, "Property": prop},
                "Name": f"{src}.{prop}",
            }
        )
        keys.append(prop)
    query = {"Version": 2, "From": frm, "Select": select}
    if where:
        query["Where"] = where
    binding = {
        "Primary": {"Groupings": [{"Projections": list(range(len(select)))}]},
        "DataReduction": {"DataVolume": 3, "Primary": {"Window": {"Count": 30000}}},
        "Version": 1,
    }
    res = pbi.query(query, binding)
    rows = decode_dsr(res)
    # map G0..Gn / M0 names back to property names, in select order
    out = []
    for r in rows:
        vals = list(r.values())
        out.append(dict(zip(keys, vals)))
    return out


def dump_model(s: requests.Session) -> None:
    pbi = PowerBI(s)
    print("api", pbi.api)
    data = pbi.load_model()
    out = TEMP_DIR / "pbi_model.json"
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print("model", pbi.model_id, "sections", len(pbi.exploration.get("sections", [])), out)
    sch = pbi.schema()
    out = TEMP_DIR / "pbi_schema.json"
    out.write_text(json.dumps(sch, ensure_ascii=False, indent=1), encoding="utf-8")
    print("schema", out)


RAW_FILE = PORTAL_DIR / "franzefoss_ordrelinjer.json"
CSV_FILE = Path("prosjektering/ombruk/avfall/franzefoss.csv")
SITE_MATCH = "fjordgata 30"
CSV_COLUMNS = [
    "dato",
    "behandlingsdato",
    "fraksjon",
    "varenummer",
    "avfallskode",
    "serie",
    "mengde_kg",
    "behandling",
    "mottak",
    "sted_eller_ordre",
    "ordrelinje",
    "veieseddel",
    "veieseddel_ekstern",
    "fakturadato",
    "co2_utslipp_kg",
    "co2_gevinst_kg",
    "kilde",
]
# Container trips (pieces) that carry a transport emission in the portal's climate account
TRANSPORT_CSV_FILE = Path("prosjektering/ombruk/avfall/franzefoss_transport.csv")
TRANSPORT_COLUMNS = [
    "dato",
    "tjeneste",
    "varenummer",
    "antall",
    "drivlinje",
    "co2_utslipp_kg",
    "sted_eller_ordre",
    "ordrelinje",
    "kilde",
]


def co2_kg(v) -> str:
    """Portal stores order-line CO2 in tonnes CO2e; the CSV uses kg."""
    if v in (None, ""):
        return ""
    return f"{1000 * to_number(v):.2f}"


def line_id_of(r: dict) -> str:
    line_id = str(r.get("OrderLine_ID") or "")
    if "." in line_id:
        line_id = line_id.rstrip("0").rstrip(".")
    return line_id


def to_date(ms) -> str:
    if ms in (None, ""):
        return ""
    return dt.datetime.fromtimestamp(int(ms) / 1000, dt.UTC).strftime("%Y-%m-%d")


def to_number(v) -> float:
    s = str(v if v is not None else 0).rstrip("DML")
    return float(s)


def is_site(row: dict) -> bool:
    text = " ".join(
        str(row.get(k) or "") for k in ("DeliveryAddress", "Contract_Name", "Order_Name")
    ).lower()
    return SITE_MATCH in text


def fetch_raw() -> None:
    s = session()
    pbi = PowerBI(s)
    pbi.load_model()
    rows = fetch_order_lines(pbi)
    others = [r for r in rows if not is_site(r)]
    site_rows = [r for r in rows if is_site(r)]
    if others:
        addrs = sorted({str(r.get("DeliveryAddress")).split("\n")[0] for r in others})
        print(f"NOTE: {len(others)} order lines for other addresses skipped: {len(addrs)} addresses")
    item_ids = sorted({str(r["Item_ID"]) for r in site_rows if r.get("Item_ID")})
    vehicle_ids = sorted({str(r["Vehicle_ID"]) for r in site_rows if r.get("Vehicle_ID")})
    factors = fetch_optional("emission factors", lambda: fetch_factors(pbi, item_ids)) if item_ids else []
    factors = keep_own_vehicles(factors, vehicle_ids)
    vehicles = fetch_optional("vehicles", lambda: fetch_vehicles(pbi, vehicle_ids)) if vehicle_ids else []
    payload = {
        "kilde": "Franzefoss kundeportal, Avfallsrapport (Power BI), tabell 'FGJ Order' med 'FGJ Items' og 'FGJ Customer'; "
        "utslippsfaktorer fra 'FGJ CO2EmissionFactor' og kjoeretoey fra 'FGJ Vehicle' (uten registreringsnummer)",
        "url": BASE + REPORT_PAGE,
        "hentet": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
        "filter": "ingen filter i spoerringen paa ordrelinjer; portalen begrenser til kundens egne data. "
        "Faktorer og kjoeretoey er filtrert paa varenumrene og kjoeretoeyene i ordrelinjene.",
        "datoformat": "dato-felt er millisekunder siden 1970-01-01 UTC",
        "antall_linjer": len(site_rows),
        "linjer": site_rows,
        "co2_faktorer": factors,
        "kjoeretoey": vehicles,
    }
    RAW_FILE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"raw: {len(site_rows)} order lines -> {RAW_FILE}")


def build_csv() -> None:
    payload = json.loads(RAW_FILE.read_text(encoding="utf-8"))
    hentet = payload["hentet"][:10]
    source = f"Franzefoss kundeportal, Avfallsrapport (Power BI), hentet {hentet}"
    drivelines = {str(v["Vehicle_ID"]): v.get("VehicleDriveline") or "" for v in payload.get("kjoeretoey") or []}
    has_co2 = any("OrderLine_CO2Emission" in r for r in payload["linjer"])
    out_rows = []
    transport_rows = []
    for r in payload["linjer"]:
        if r.get("OrderUnitMoU") != "kg":
            # services (container, transport, fees) are counted in pieces/days;
            # container trips carry the transport emission, kept in a separate table
            if has_co2 and to_number(r.get("OrderLine_CO2Emission")) != 0:
                transport_rows.append(
                    {
                        "dato": to_date(r.get("OrderDate")),
                        "tjeneste": r.get("Item_Name") or "",
                        "varenummer": r.get("Item_ID") or "",
                        "antall": f"{to_number(r.get('OrderLine Qty')):g}",
                        "drivlinje": drivelines.get(str(r.get("Vehicle_ID")), ""),
                        "co2_utslipp_kg": co2_kg(r.get("OrderLine_CO2Emission")),
                        "sted_eller_ordre": f"{r.get('Order_ID')} {r.get('Order_Name') or ''}".strip(),
                        "ordrelinje": line_id_of(r),
                        "kilde": source,
                    }
                )
            continue
        item_id = r.get("Item_ID") or ""
        code = str(r.get("ItemWasteMaterial_ID") or "")
        line_id = line_id_of(r)
        out_rows.append(
            {
                "dato": to_date(r.get("OrderDate")),
                "behandlingsdato": to_date(r.get("ItemHandlingDate")),
                "fraksjon": r.get("Item_Name") or "",
                "varenummer": item_id,
                "avfallskode": code,
                "serie": r.get("ItemWasteCode_ID") or "",
                "mengde_kg": f"{to_number(r.get('OrderLine Qty')):.0f}",
                "behandling": r.get("ItemHandlingCode_Name") or "",
                "mottak": r.get("FGJDumpLocation") or "",
                "sted_eller_ordre": f"{r.get('Order_ID')} {r.get('Order_Name') or ''}".strip(),
                "ordrelinje": line_id,
                "veieseddel": r.get("ScaleIT_WeighingSlip_ID") or "",
                "veieseddel_ekstern": r.get("ExternalWeighingSlip") or "",
                "fakturadato": to_date(r.get("InvoiceDate")),
                "co2_utslipp_kg": co2_kg(r.get("OrderLine_CO2Emission")) if has_co2 else "",
                "co2_gevinst_kg": co2_kg(r.get("OrderLine_CO2Gain")) if has_co2 else "",
                "kilde": source,
            }
        )
    out_rows.sort(key=lambda x: (x["dato"], x["sted_eller_ordre"], x["ordrelinje"]))
    with CSV_FILE.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
        w.writeheader()
        w.writerows(out_rows)
    print(f"csv: {len(out_rows)} deliveries -> {CSV_FILE}")
    if has_co2:
        transport_rows.sort(key=lambda x: (x["dato"], x["sted_eller_ordre"], x["ordrelinje"]))
        with TRANSPORT_CSV_FILE.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=TRANSPORT_COLUMNS)
            w.writeheader()
            w.writerows(transport_rows)
        print(f"csv: {len(transport_rows)} container trips with transport CO2 -> {TRANSPORT_CSV_FILE}")
    summarize(out_rows)
    if has_co2:
        summarize_co2(out_rows, transport_rows, payload.get("co2_faktorer") or [])


def summarize_co2(rows: list[dict], transport: list[dict], factors: list[dict]) -> None:
    print("CO2 per fraction (Franzefoss climate account): kg waste, kg CO2e emission, kg CO2e gain")
    by_frac: dict[str, list[float]] = {}
    for r in rows:
        acc = by_frac.setdefault(r["fraksjon"], [0.0, 0.0, 0.0])
        acc[0] += float(r["mengde_kg"])
        acc[1] += float(r["co2_utslipp_kg"] or 0)
        acc[2] += float(r["co2_gevinst_kg"] or 0)
    for k, (kg, em, gain) in sorted(by_frac.items()):
        print(f"  {k}: {kg:.0f} kg, emission {em:.1f}, gain {gain:.1f}")
    waste_em = sum(v[1] for v in by_frac.values())
    waste_gain = sum(v[2] for v in by_frac.values())
    waste_kg = sum(v[0] for v in by_frac.values())
    tr_em = sum(float(t["co2_utslipp_kg"]) for t in transport)
    tr_n = sum(float(t["antall"]) for t in transport)
    print(f"  waste total: emission {waste_em:.1f} kg ({waste_em / waste_kg:.3f} t/t), gain {waste_gain:.1f} kg")
    print(f"  transport: {len(transport)} lines, {tr_n:g} trips, emission {tr_em:.1f} kg")
    print(f"  total emission incl. transport: {waste_em + tr_em:.1f} kg")
    by_drive: dict[str, float] = {}
    for t in transport:
        by_drive[t["drivlinje"]] = by_drive.get(t["drivlinje"], 0) + float(t["antall"])
    print(f"  trips per driveline: {by_drive}")
    print("emission factors (kg CO2e per tonne, or per trip for transport):")
    for f in factors:
        print(f"  {f}")


def summarize(rows: list[dict]) -> None:
    by_frac: dict[tuple, float] = {}
    by_year: dict[tuple, float] = {}
    by_handling: dict[str, float] = {}
    total = 0.0
    for r in rows:
        kg = float(r["mengde_kg"])
        total += kg
        key = (r["avfallskode"], r["fraksjon"], r["behandling"])
        by_frac[key] = by_frac.get(key, 0) + kg
        yk = (r["dato"][:4], r["fraksjon"])
        by_year[yk] = by_year.get(yk, 0) + kg
        by_handling[r["behandling"]] = by_handling.get(r["behandling"], 0) + kg
    print(f"period {min(r['dato'] for r in rows)} .. {max(r['dato'] for r in rows)}")
    print("per fraction (code, name, handling): kg, count")
    for k, v in sorted(by_frac.items()):
        n = sum(1 for r in rows if (r["avfallskode"], r["fraksjon"], r["behandling"]) == k)
        print(f"  {k}: {v:.0f} kg, {n} deliveries")
    print("per year and fraction:")
    for k, v in sorted(by_year.items()):
        print(f"  {k}: {v:.0f}")
    for y in sorted({k[0] for k in by_year}):
        print(f"  year {y} total: {sum(v for k, v in by_year.items() if k[0] == y):.0f}")
    print("per handling:")
    for k, v in sorted(by_handling.items()):
        print(f"  {k}: {v:.0f} kg ({100 * v / total:.1f} %)")
    mixed = sum(float(r["mengde_kg"]) for r in rows if r["avfallskode"] == "9912")
    print(f"total {total:.0f} kg; mixed waste {mixed:.0f} kg; sorting rate {100 * (1 - mixed / total):.1f} %")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true", help="rebuild CSV from saved raw data, no login")
    ap.add_argument("--dump-model", action="store_true", help="debug: save Power BI model/schema to temp")
    ap.add_argument("--temp-dir", default=str(TEMP_DIR), help="folder for --dump-model output")
    args = ap.parse_args()
    set_temp_dir(Path(args.temp_dir))
    PORTAL_DIR.mkdir(parents=True, exist_ok=True)
    if args.offline:
        build_csv()
        return
    if args.dump_model:
        TEMP_DIR.mkdir(parents=True, exist_ok=True)
        dump_model(session())
        return
    fetch_raw()
    build_csv()


if __name__ == "__main__":
    main()
