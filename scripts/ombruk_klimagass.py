"""Climate gas calculation for the reuse and flexibility study (Fjordgata 30).

Reads mengder.csv, faktorer.csv and beregning_inndata.json in
prosjektering/ombruk/klimagass/ and writes resultat.json and resultat.md there.
Every number in resultat.md comes from this script or its input files.

    uv run scripts/ombruk_klimagass.py           # write resultat.json and resultat.md
    uv run scripts/ombruk_klimagass.py --check   # print "ok" if both files are up to date

Scenarios (metode.md section 7.2): R = demolition and a new mini-storage building,
S = rehabilitation without reuse, T = rehabilitation with reuse. Gains: R - S
(rehabilitation, theme 2), S - T (reuse, theme 1), R - T (total). Low, medium and
high gain cases follow metode.md section 8. Internal unit is kg CO2e.

The script warns (stderr) when a row in mengder.csv with a value is neither used
nor listed under "utelatt" or "ikke_brukt" in the input file.
"""

import argparse
import copy
import csv
import json
import math
import re
import sys
from pathlib import Path

BASE = Path("prosjektering/ombruk/klimagass")
QUANTITIES_CSV = BASE / "mengder.csv"
FACTORS_CSV = BASE / "faktorer.csv"
INPUT_JSON = BASE / "beregning_inndata.json"
OUT_JSON = BASE / "resultat.json"
OUT_MD = BASE / "resultat.md"

CASES = ("lav", "middels", "hoy")
CASE_LABEL = {"lav": "Lav", "middels": "Middels", "hoy": "Høy"}
CASE_ADJ = {"lav": "lavt", "middels": "middels", "hoy": "høyt"}
MODULES = ("A1-A3", "A4", "A5", "B2/B4", "C1", "C2", "C3-C4")
MODULE_LABEL = {"A1-A3": "A1–A3", "A4": "A4", "A5": "A5", "B2/B4": "B2, B4", "C1": "C1",
                "C2": "C2", "C3-C4": "C3, C4"}
B6_KEYS = ("strom_norsk", "strom_eu", "fv_norsk", "fv_eu")
B6_SHORT = {"strom_norsk": "norsk strømmiks", "strom_eu": "europeisk strømmiks",
            "fv_norsk": "fjernvarme (norsk miks)", "fv_eu": "fjernvarme (europeisk miks)"}
B6_LABEL = {"strom_norsk": "strøm, norsk forbruksmiks", "strom_eu": "strøm, europeisk forbruksmiks",
            "fv_norsk": "fjernvarme, med norsk strømmiks", "fv_eu": "fjernvarme, med europeisk strømmiks"}
ROW_PREFIX = {"M1": "areal", "M2": "areal i kontorprosjektet", "M3": "areal til sammenligning", "M4": "det eksisterende bygget",
              "M5": "nye materialer", "M7": "levert avfall", "M8": "gjenstående avfall", "M9": "transport",
              "M10": "ombrukt i bygget", "M11": "ombruk hos andre", "M12": "tømmer som blir stående",
              "M13": "densitet", "M14": "driftsenergi", "M15": "bevarte deler med vedlikehold",
              "M16": "treverket i 3.–5. etasje"}
UPPER_LABEL = {"nedplukking": "nedplukking og reetablering", "reparasjon": "reparasjon på stedet"}


# ---------------------------------------------------------------- formatting

def num(x, d=0):
    s = f"{abs(x):,.{d}f}".replace(",", " ").replace(".", ",")
    return ("−" + s) if x < 0 and float(f"{abs(x):.{d}f}") != 0 else s


def numv(x):
    """Number as written in the input: no trailing decimals."""
    return num(x, 0) if float(x).is_integer() else num(x, len(repr(float(x)).split(".")[1]))


def tonnes(kg):
    t = kg / 1000
    a = abs(t)
    if a >= 9.95:
        return num(t, 0)
    if a >= 0.995:
        return num(t, 1)
    return num(t, 2)


def pct(x):
    a = abs(x)
    if a >= 9.95:
        return num(x, 0) + " %"
    if a >= 0.995:
        return num(x, 1) + " %"
    return num(x, 2) + " %"


def kgm2(kg, area):
    return num(kg / area, 0)


def table(header, rows, align=None):
    align = align or [":---"] + ["---:"] * (len(header) - 1)
    out = ["| " + " | ".join(header) + " |", "|" + "|".join(align) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def expand_ids(text):
    """'M5.35–M5.41, M8.02' -> list of row ids."""
    out = []
    for part in re.split(r",\s*", text):
        m = re.fullmatch(r"(M\d+)\.(\d+)[–-]M\d+\.(\d+)", part.strip())
        if m:
            out += [f"{m.group(1)}.{i:02d}" for i in range(int(m.group(2)), int(m.group(3)) + 1)]
        elif re.fullmatch(r"M\d+\.\d+", part.strip()):
            out.append(part.strip())
    return out


# ---------------------------------------------------------------- loading

def to_float(s):
    s = (s or "").strip()
    return float(s) if s else None


def load_quantities():
    out = {}
    with QUANTITIES_CSV.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            row = dict(row)
            for k in ("verdi", "lav", "hoy"):
                row[k] = to_float(row[k])
            out[row["id"]] = row
    return out


def iobc(row):
    """GWP without biogenic uptake: total minus the biogenic part (metode.md 6.2)."""
    total = float(row["gwp_total_kgco2e"])
    bio = to_float(row["gwp_biogen_kgco2e"])
    return total - bio if bio is not None else total


# ---------------------------------------------------------------- model

class Model:
    def __init__(self):
        self.inp = json.loads(INPUT_JSON.read_text(encoding="utf-8"))
        self.q = load_quantities()
        self.used = set()
        with FACTORS_CSV.open(encoding="utf-8") as f:
            self.factor_rows = list(csv.DictReader(f))
        p = self.inp["parametre"]
        self.p = p
        self.svinn = {k: v for k, v in p["kapp_svinn"].items() if k != "kilde"}
        self.generic = p["generisk_paslag"]["verdi"]
        tk = [r for r in self.factor_rows if r["materiale"] == p["a4_tonnkm"]["materiale"]
              and r["produkt"].startswith(p["a4_tonnkm"]["produkt_starter"])]
        if len(tk) != 1:
            sys.exit("transport factor not found in faktorer.csv")
        self.tkm = float(tk[0]["gwp_total_kgco2e"])
        self.a4_km = self.val(p["a4_forenklet_km"]["id"])
        self.mat = {k: self.material(k, s) for k, s in self.inp["faktorer"].items()}
        self.area_t = self.val(p["areal_tiltak_id"]["verdi"])
        self.dens_wood_waste = self.val(p["tre_avfall_densitet_id"]["verdi"]) / 1000

    def val(self, qid, key="verdi"):
        if qid not in self.q:
            sys.exit(f"{qid} not in mengder.csv")
        self.used.add(qid)
        row = self.q[qid]
        v = row[key] if key != "verdi" and row[key] is not None else row["verdi"]
        if v is None:
            sys.exit(f"{qid} has no value")
        return v

    def factor_modules(self, materiale, epd):
        rows = [r for r in self.factor_rows if r["materiale"] == materiale and r["epd_nr"] == epd]
        if not rows:
            sys.exit(f"factor {materiale} / {epd} not found in faktorer.csv")
        return rows, {r["modul"]: iobc(r) for r in rows}

    def material(self, key, spec):
        rows, mods = self.factor_modules(spec["materiale"], spec["epd"])
        dens = to_float(rows[0]["densitet_kg_m3"])
        if "A4" in mods:
            a4, a4_src = mods["A4"], "EPD"
        elif dens and spec["enhet"] == "m³":
            a4, a4_src = dens / 1000 * self.a4_km * self.tkm, "forenklet"
        else:
            a4, a4_src = 0.0, "mangler"
        alt = None
        if spec.get("alternativ_epd"):
            alt = self.factor_modules(spec["materiale"], spec["alternativ_epd"])[1]["A1-A3"]
        return {
            "key": key, "materiale": spec["materiale"], "produkt": rows[0]["produkt"],
            "epd": spec["epd"], "enhet": spec["enhet"], "per": spec["per_mengdeenhet"],
            "a13": mods["A1-A3"], "a4": a4, "a4_src": a4_src, "a13_alternativ": alt,
            "b2": mods.get("B2", 0.0), "b4": mods.get("B4", 0.0),
            "c2": mods.get("C2", 0.0), "c34": mods.get("C3", 0.0) + mods.get("C4", 0.0),
            "svinn": self.svinn[spec["svinn"]], "svinn_key": spec["svinn"],
            "paslag": self.generic if spec.get("paslag") else 0.0,
            "kilde": spec["kilde"], "begrunnelse": spec["begrunnelse"],
        }

    # ------------------------------------------------------------ settings

    def settings(self, case):
        p = self.p
        return {
            "case": case,
            "periode": p["periode_ar"]["verdi"],
            "nybygg": p["nybygg_kg_m2"][case],
            "nybygg_a1a5": p["nybygg_a1a5_kg_m2"][case],
            "areal_ref_id": p["areal_referanse_id"][case],
            "areal_ref_key": "verdi",
            "etasjer": self.inp["valg"]["etasjer_3_5"]["hovedtilfelle"],
            "bta_key": {"lav": "lav", "middels": "verdi", "hoy": "hoy"}[case],
            "c1": p["riving_c1_kg_m2"][case],
            "paslag": p["mengde_paslag"][case],
            "paslag_alle": False,
            "ik_paslag": p["ikke_kartlagt_paslag"]["verdi"],
            "ombruk_red": p["ombruk_reduksjon"][case],
            "klasse_n": p["ombruk_bare_klasse_n"][case],
            "tre_c3": p["avfall_kg_per_tonn"]["tre"][case],
            "spenn": p["mengde_spenn"][case],
            "grunn": self.inp["valg"]["grunnarbeider"][case],
            "stolper": self.inp["valg"]["stolper"]["hovedtilfelle"],
            "plater": self.inp["valg"]["stalplater"]["hovedtilfelle"],
            "utskiftinger": p["ukjent_levetid_utskiftinger"]["verdi"],
        }

    # ------------------------------------------------------------ building blocks

    def new_item(self, m, qty, paslag=0.0):
        units = qty * m["per"] * (1 + paslag)
        a13 = units * m["a13"] * (1 + m["paslag"])
        a4 = units * m["a4"]
        return {"A1-A3": a13, "A4": a4, "A5": m["svinn"] * (a13 + a4)}

    def window_b(self, n, periode):
        m = self.mat["vindu"]
        life = self.p["vindu"]["levetid_ar"]
        glass_at = self.p["vindu"]["glassinnsats_ar"]
        replacements = math.ceil(periode / life) - 1
        glass = sum(1 for k in range(replacements + 1) if k * life + glass_at < periode)
        full = m["a13"] + m["a4"] + m["svinn"] * (m["a13"] + m["a4"]) + m["c2"] + m["c34"]
        b2 = n * m["b2"] * periode / life
        b4 = n * (glass * m["b4"] + replacements * full)
        return b2 + b4

    def qnew(self, qid, s):
        return self.val(qid, s["spenn"])

    def upper(self, key="verdi"):
        """Timber in the 3rd-5th floor per storey: damaged and undamaged, with and without the floors."""
        rows, tot = [], {"tommer": 0.0, "gulv": 0.0, "skadet": 0.0, "uskadd": 0.0, "skadet_tommer": 0.0,
                         "uskadd_tommer": 0.0}
        for r in self.inp["etasjer_3_5"]["rader"]:
            tim, fl, sh = self.val(r["tommer"], key), self.val(r["gulv"], key), self.val(r["andel"])
            x = {"etasje": r["etasje"], "andel": sh, "tommer": tim, "gulv": fl, "skadet": sh * (tim + fl),
                 "uskadd": (1 - sh) * (tim + fl), "skadet_tommer": sh * tim, "uskadd_tommer": (1 - sh) * tim}
            rows.append(x)
            for k in tot:
                tot[k] += x[k]
        return rows, tot

    def waste_factor(self, fraction, s):
        if fraction == "tre":
            return s["tre_c3"]
        return self.p["avfall_kg_per_tonn"][fraction]["verdi"]

    def active_new(self, s):
        out = []
        for item in self.inp["nye_materialer"]:
            if item.get("valg") == "stolper_betong" and s["stolper"] != "stolper_betong":
                continue
            if item.get("valg") == "plater_nye" and s["plater"] != "plater_nye":
                continue
            out.append(item)
        return out

    # ------------------------------------------------------------ scenario S and T

    def rehab(self, s, with_reuse):
        """Rehabilitation without (S) or with (T) reuse. Returns list of posts."""
        posts = []
        ik_parts = self.p["ikke_kartlagt_paslag"]["deler"]
        exempt = self.p["mengde_paslag"]["unntak"]

        def pas_for(qid, part):
            """Low-case surcharge: only estimated quantities not already covered by the fixed surcharge."""
            if s["paslag_alle"]:
                return s["paslag"]
            ok = (self.q[qid]["status"] in ("anslag", "ikke kartlagt") and part not in ik_parts
                  and qid not in exempt)
            return s["paslag"] if ok else 0.0

        def add(pid, label, part, site, em, kind):
            row = {m: 0.0 for m in MODULES}
            row.update(em)
            posts.append({"id": pid, "tekst": label, "del": part, "stedsbetinget": site,
                          "type": kind, "moduler": row})

        n_new_windows = self.qnew("M5.32", s)
        plates_new = s["plater"] == "plater_nye"
        active = self.active_new(s)
        arm_id = self.inp["armering_fordelt"]["id"]
        armering_total = self.val(arm_id, s["spenn"])
        armed_volume = sum(self.val(i["id"]) for i in active if i.get("armert"))
        for item in active:
            pas = pas_for(item["id"], item["del"])
            m = self.mat[item["faktor"]]
            qty = self.qnew(item["id"], s)
            em = self.new_item(m, qty, pas)
            b = 0.0
            if item.get("vindu"):
                b += self.window_b(qty * (1 + pas), s["periode"])
            if item.get("ukjent_levetid"):
                b += s["utskiftinger"] * sum(em.values())
            em["B2/B4"] = b
            label = self.q[item["id"]]["mengde"]
            site = bool(item.get("stedsbetinget"))
            add(item["id"], label, item["del"], site, em, "nytt")
            if item.get("armert"):
                kg = armering_total * self.val(item["id"]) / armed_volume
                em_a = self.new_item(self.mat[self.inp["armering_fordelt"]["faktor"]], kg, pas_for(arm_id, item["del"]))
                add(item["id"] + "+" + arm_id, "Armering i " + label[0].lower() + label[1:],
                    item["del"], site, em_a, "nytt")

        # Reused in the building (posts under the quay)
        reuse_volume = 0.0
        for item in self.inp["ombruk_i_bygget"]:
            if item.get("valg") == "stolper_ombrukt" and s["stolper"] != "stolper_ombrukt":
                continue
            vol = self.val(item["id"])
            reuse_volume += vol
            m = self.mat[item["erstatter"]]
            label = self.q[item["id"]]["mengde"]
            if with_reuse:
                a13 = vol * m["per"] * m["a13"] * (1 - s["ombruk_red"])
                em = {"A1-A3": a13, "A4": 0.0, "A5": m["svinn"] * a13}
                kind = "ombrukt"
            else:
                em = self.new_item(m, vol)
                kind = "nytt i stedet for ombruk"
                label += f" (i S kjøpes like mye nytt {m['materiale']})"
            add(item["id"], label, item["del"], False, em, kind)

        # 3rd-5th floor: damaged timber replaced with new; undamaged kept (repair) or reused (dismantling)
        _, up = self.upper({"verdi": "verdi", "hoy": "hoy", "lav": "lav"}[s["spenn"]])
        m = self.mat[self.inp["etasjer_3_5"]["erstatter"]]
        pas_up = s["paslag"] if s["paslag_alle"] else 0.0
        add("M16 (skadet)", "3.–5. etasje: nytt konstruksjonsvirke for det skadde treverket", "etasjer", False,
            self.new_item(m, up["skadet"], pas_up), "nytt")
        if s["etasjer"] == "nedplukking":
            if with_reuse:
                a13 = up["uskadd"] * m["per"] * m["a13"] * (1 - s["ombruk_red"])
                add("M16 (uskadd)", "3.–5. etasje: uskadd treverk plukket ned og satt opp igjen", "etasjer", False,
                    {"A1-A3": a13, "A4": 0.0, "A5": m["svinn"] * a13}, "ombrukt")
            else:
                add("M16 (uskadd)", "3.–5. etasje: uskadd treverk (i S kjøpes like mye nytt konstruksjonsvirke)",
                    "etasjer", False, self.new_item(m, up["uskadd"]), "nytt i stedet for ombruk")

        # Maintenance and replacement of kept parts
        n_kept = self.val("M15.03") + (self.val("M5.32") - n_new_windows)
        add("M15.03", f"Vinduer som blir stående ({num(n_kept)} stk)", "bevart", False,
            {"B2/B4": self.window_b(n_kept, s["periode"]) * (1 + pas_for("M15.03", "bevart"))}, "bevart")
        if s["utskiftinger"]:
            em = self.new_item(self.mat["kledning"], self.val("M15.01", s["spenn"]), pas_for("M15.01", "bevart"))
            add("M15.01", f"Trekledning på gavlveggene skiftes {num(s['utskiftinger'])} gang(er)", "bevart",
                False, {"B2/B4": s["utskiftinger"] * sum(em.values())}, "bevart")
            if not plates_new:
                em = self.new_item(self.mat["stalplate"], self.val("M15.06", s["spenn"]), pas_for("M15.06", "bevart"))
                add("M15.06", f"Stålplater på langveggene skiftes {num(s['utskiftinger'])} gang(er)", "bevart",
                    False, {"B2/B4": s["utskiftinger"] * sum(em.values())}, "bevart")

        # Fixed surcharge for known items without quantity (M5.35-M5.41, M15.02, M15.04, M15.05)
        parts = self.p["ikke_kartlagt_paslag"]["deler"]
        base = [q for q in posts if q["del"] in parts and q["type"] in ("nytt", "bevart")]
        em = {m: s["ik_paslag"] * sum(q["moduler"][m] for q in base) for m in MODULES}
        add("påslag", "Påslag for kjente mengder som ikke er kartlagt", "paslag", False, em, "påslag")

        # Waste
        for w in self.waste_items(s, n_new_windows, plates_new, reuse_volume, with_reuse):
            add(w["id"], w["tekst"], "avfall", False, {"C3-C4": w["kg"]}, "avfall")
        bta = self.val(self.p["bta_riving_id"]["verdi"], s["bta_key"])
        add("C2", "Transport av avfall, nøkkeltall per m² BTA", "avfall", False,
            {"C2": bta * self.p["riving_c2_kg_m2"]["verdi"]}, "avfall")
        return posts

    def waste_items(self, s, n_new_windows, plates_new, reuse_volume, with_reuse):
        """Waste fractions (C3-C4, fossil). Returns list with tonnes and kg CO2e."""
        out = []
        win = self.mat["vindu"]
        rho_c = self.p["betong_densitet_t_m3"]["verdi"]

        def put(qid, text, fraction, t=None, count=None):
            kg = count * win["c34"] if fraction == "vindu" else t * self.waste_factor(fraction, s)
            out.append({"id": qid, "tekst": text, "fraksjon": fraction, "tonn": t, "stk": count, "kg": kg})

        for w in self.inp["avfall"]:
            row = self.q[w["id"]]
            v = self.val(w["id"])
            if w["fraksjon"] == "vindu":
                put(w["id"], row["mengde"], "vindu", count=n_new_windows)
                continue
            unit = row["enhet"]
            if unit == "kg":
                t = v / 1000
            elif unit == "tonn":
                t = v
            elif unit == "m³" and w["fraksjon"] == "betong":
                t = v * rho_c
            elif unit == "m³" and w["fraksjon"] == "tre":
                t = v * self.dens_wood_waste
            else:
                sys.exit(f"unit {unit} for {w['id']}")
            put(w["id"], row["mengde"], w["fraksjon"], t=t)
        if plates_new:
            t = self.qnew("M5.33", s) * self.p["stalplate_kg_m2"]["verdi"] / 1000
            put("M5.33", "Dagens stålplater på langveggene (metall til gjenvinning)", "metall", t=t)
        if not with_reuse and reuse_volume:
            put("M10.01", "Stokker som i tiltaket brukes som stolper", "tre", t=reuse_volume * self.dens_wood_waste)
        _, up = self.upper({"verdi": "verdi", "hoy": "hoy", "lav": "lav"}[s["spenn"]])
        put("M16 (skadet)", "3.–5. etasje: skadet treverk, til energigjenvinning", "tre", t=up["skadet"] * self.dens_wood_waste)
        if s["etasjer"] == "nedplukking" and not with_reuse:
            put("M16 (uskadd)", "3.–5. etasje: uskadd treverk som i tiltaket ombrukes", "tre",
                t=up["uskadd"] * self.dens_wood_waste)
        # With concrete posts the reusable logs go to others instead (added to M11.01)
        extra = self.val("M10.01") if s["stolper"] == "stolper_betong" else 0.0
        for item in self.inp["ombruk_hos_andre"]:
            counts_as_reuse = with_reuse and not (s["klasse_n"] and item.get("klasse") == "O")
            if counts_as_reuse:
                continue
            row = self.q[item["id"]]
            if item["avfall"] == "vindu":
                put(item["id"], row["mengde"], "vindu", count=self.val(item["id"]))
            else:
                vol = self.val(item["id"]) + (extra if item["id"] == "M11.01" else 0.0)
                put(item["id"], row["mengde"], "tre", t=vol * self.dens_wood_waste)
        return out

    # ------------------------------------------------------------ scenario R

    def reference(self, s, site):
        area = self.val(s["areal_ref_id"], s["areal_ref_key"])
        bta = self.val(self.p["bta_riving_id"]["verdi"], s["bta_key"])
        mods = {m: 0.0 for m in MODULES}
        posts = [
            {"tekst": "Nytt minilager, A1–A5", "moduler": {**mods, "A1-A3": area * s["nybygg_a1a5"]}},
            {"tekst": "Nytt minilager, B2 og B4", "moduler": {**mods, "B2/B4": area * (s["nybygg"] - s["nybygg_a1a5"])}},
            {"tekst": "Riving av dagens bygg, C1", "moduler": {**mods, "C1": bta * s["c1"]}},
            {"tekst": "Transport av riveavfallet, C2", "moduler": {**mods, "C2": bta * self.p["riving_c2_kg_m2"]["verdi"]}},
        ]
        if s["grunn"] == "begge":
            posts.append({"tekst": "Fundamentene mot kanalen og pelene, som i rehabiliteringen",
                          "moduler": {**mods, **site}})
        return {"areal": area, "bta": bta, "poster": posts}

    # ------------------------------------------------------------ full run

    def run(self, s):
        S = self.rehab(s, with_reuse=False)
        T = self.rehab(s, with_reuse=True)
        site = {m: sum(p["moduler"][m] for p in S if p["stedsbetinget"]) for m in MODULES}
        if s["grunn"] == "utenfor":
            S = [p for p in S if not p["stedsbetinget"]]
            T = [p for p in T if not p["stedsbetinget"]]
        R = self.reference(s, site)
        r = sum(sum(p["moduler"].values()) for p in R["poster"])
        sv = sum(sum(p["moduler"].values()) for p in S)
        tv = sum(sum(p["moduler"].values()) for p in T)
        rb = sum(p["moduler"]["B2/B4"] for p in R["poster"])
        tb = sum(p["moduler"]["B2/B4"] for p in T)
        return {"settings": s, "R": R, "S": S, "T": T, "r": r, "s": sv, "t": tv,
                "site": sum(site.values()), "tema2": r - sv, "tema1": sv - tv, "g": r - tv,
                "g_b": rb - tb, "g_a": (r - rb) - (tv - tb), "r_b": rb, "t_b": tb}

    def b6(self, periode):
        e = self.inp["energi"]
        area = self.val(e["areal_id"]["verdi"])
        office = e["kontor_m2"]["verdi"]
        storage = sum(e["lager_uten_romoppvarming_kwh_m2"]["poster"].values())
        net_new = (office * e["tek_kontor_kwh_m2"]["verdi"] + (area - office) * storage) / area
        net_after = e["netto_etter_tiltak_kwh_m2"]["verdi"]
        del_after = self.val(e["levert_etter_tiltak_id"]["verdi"])
        del_new = net_new * del_after / net_after
        d_e = del_after - del_new
        kwh = d_e * area * periode
        f = {"strom_norsk": e["strom_kg_kwh"]["norsk"], "strom_eu": e["strom_kg_kwh"]["europeisk"],
             "fv_norsk": e["fjernvarme_kg_kwh"]["norsk"], "fv_eu": e["fjernvarme_kg_kwh"]["europeisk"]}
        return {"areal": area, "kontor": office, "lager_kwh_m2": storage, "netto_nytt": net_new,
                "netto_etter": net_after, "levert_etter": del_after, "levert_nytt": del_new,
                "delta_kwh_m2": d_e, "kwh": kwh, "faktorer": f, "periode": periode,
                "kwh_nytt": del_new * area * periode, "kwh_etter": del_after * area * periode,
                "kg": {k: kwh * v for k, v in f.items()}}


def sum_modules(posts):
    out = {m: 0.0 for m in MODULES}
    for p in posts:
        for m in MODULES:
            out[m] += p["moduler"][m]
    return out


def by_part(posts, parts):
    out = {k: 0.0 for k in parts}
    for p in posts:
        out[p["del"]] += sum(p["moduler"].values())
    return out


# ---------------------------------------------------------------- calculation

def calculate():
    M = Model()
    p = M.p
    res = {"cases": {c: M.run(M.settings(c)) for c in CASES}, "b6": {}}
    for per in (p["periode_ar"]["verdi"], p["periode_ar"]["folsomhet"]):
        res["b6"][per] = M.b6(per)
    mid = M.settings("middels")

    def variant(**kw):
        s = copy.deepcopy(mid)
        s.update(kw)
        return M.run(s)

    alt_area = M.val(p["areal_referanse_id"]["lav"])
    bta_key = p["bta_riving_id"]["verdi"]
    bra_id = p["areal_referanse_id"]["folsomhet"]
    main_id = p["areal_referanse_id"]["middels"]
    sens = [
        ("areal", f"Referansebygget har samme utleibare areal som tiltaket ({num(alt_area)} m² bruttoareal)",
         dict(areal_ref_id=p["areal_referanse_id"]["lav"])),
        ("areal", f"Referansebygget med bruksarealet i søknaden, uten krypkjelleren ({num(M.val(bra_id))} m²)",
         dict(areal_ref_id=bra_id)),
        ("areal", f"Bygget og referansebygget med aksemålene ({num(M.val(main_id, 'lav'))} m²), også arealet som rives",
         dict(areal_ref_key="lav", bta_key="lav")),
        ("etasjer", "3.–5. etasje repareres på stedet i stedet for å plukkes ned (det uskadde blir stående)",
         dict(etasjer=M.inp["valg"]["etasjer_3_5"]["alternativ"])),
        ("nybygg", f"Nøkkeltall nybygg {num(p['nybygg_kg_m2']['lav'])} kg/m² (lavt)",
         dict(nybygg=p["nybygg_kg_m2"]["lav"], nybygg_a1a5=p["nybygg_a1a5_kg_m2"]["lav"])),
        ("nybygg", f"Nøkkeltall nybygg {num(p['nybygg_kg_m2']['hoy'])} kg/m² (høyt)",
         dict(nybygg=p["nybygg_kg_m2"]["hoy"], nybygg_a1a5=p["nybygg_a1a5_kg_m2"]["hoy"])),
        ("grunn", "Fundamentene mot kanalen og pelene regnes bare i rehabiliteringen", dict(grunn="bare_s")),
        ("grunn", "Fundamentene mot kanalen og pelene holdes utenfor i begge scenarioene", dict(grunn="utenfor")),
        ("mengder", f"Alle nye materialer og vedlikehold + {num(100 * p['mengde_paslag']['folsomhet'])} %, også målte og "
                    f"beregnede mengder og i tillegg til påslaget over kjelleren",
         dict(paslag=p["mengde_paslag"]["folsomhet"], paslag_alle=True)),
        ("mengder", "Mengdene øverst i spennet i mengder.csv", dict(spenn="hoy")),
        ("mengder", "Mengdene nederst i spennet i mengder.csv", dict(spenn="lav")),
        ("mengder", "Uten påslag for kjente mengder som ikke er kartlagt", dict(ik_paslag=0.0)),
        ("riving", f"Riving C1 {num(p['riving_c1_kg_m2']['lav'], 1)} kg/m²", dict(c1=p["riving_c1_kg_m2"]["lav"])),
        ("riving", f"Riving C1 {num(p['riving_c1_kg_m2']['hoy'])} kg/m²", dict(c1=p["riving_c1_kg_m2"]["hoy"])),
        ("bta", f"Bruttoareal som rives {num(M.val(bta_key, 'lav'))} m² (aksemålene)", dict(bta_key="lav")),
        ("stolper", "Stolpene under brygga av betong i stedet for ombrukt tømmer", dict(stolper="stolper_betong")),
        ("plater", "Stålplatene på langveggene beholdes", dict(plater="plater_beholdes")),
        ("ombruk", f"Ombruk etter DiBKs regel ({num(100 * p['ombruk_reduksjon']['hoy'])} % lavere produksjonsutslipp)",
         dict(ombruk_red=p["ombruk_reduksjon"]["hoy"])),
        ("avfall", f"Avfallsbehandling av tre {num(p['avfall_kg_per_tonn']['tre']['lav'])} kg/t",
         dict(tre_c3=p["avfall_kg_per_tonn"]["tre"]["lav"])),
        ("levetid", "Tekking, stålplater og kledning skiftes ikke i perioden", dict(utskiftinger=0)),
        ("periode", f"Beregningsperiode {p['periode_ar']['folsomhet']} år", dict(periode=p["periode_ar"]["folsomhet"])),
    ]
    res["sens"] = [(g, label, variant(**kw)) for g, label, kw in sens]
    combos = {}
    for c in CASES:
        for grunn in ("begge", "bare_s"):
            s = M.settings(c)
            s["grunn"] = grunn
            combos[(c, grunn)] = M.run(s)
    res["combos"] = combos
    upper = {}
    for c in CASES:
        for alt in (M.inp["valg"]["etasjer_3_5"]["hovedtilfelle"], M.inp["valg"]["etasjer_3_5"]["alternativ"]):
            s = M.settings(c)
            s["etasjer"] = alt
            upper[(c, alt)] = M.run(s)
    res["etasjer"] = upper
    # break-even key figure for new building, medium case
    be = {}
    for grunn in ("begge", "bare_s"):
        for tag, area_id in (("", None), ("_lavt_areal", p["areal_referanse_id"]["lav"])):
            kw = {"grunn": grunn}
            if area_id:
                kw["areal_ref_id"] = area_id
            a = variant(nybygg=0, nybygg_a1a5=0, **kw)
            b = variant(nybygg=100, nybygg_a1a5=100, **kw)
            be[grunn + tag] = -a["g"] / ((b["g"] - a["g"]) / 100)
    res["breakeven"] = be
    return M, res


def case_b6(M, res, c):
    """Operational energy subtracted in the case's own assumption (metode.md 8.1)."""
    b6 = res["b6"][M.p["periode_ar"]["verdi"]]
    keys = M.inp["energi"]["tilfeller"][c]
    return keys, {k: b6["kg"][k] for k in keys}


# ---------------------------------------------------------------- extra figures

def extras(M, res):
    p = M.p
    mid = res["cases"]["middels"]
    s = mid["settings"]
    out = {}
    dens = {k: M.val(p["torr_densitet_id"]["verdi"], k) for k in ("lav", "verdi", "hoy")}
    kept_ids = [i for i in M.q if i.startswith("M12.")]
    f = p["biogent_co2_per_kg"]["verdi"]
    kept = {k: sum(M.val(i, k) for i in kept_ids) for k in ("lav", "verdi", "hoy")}
    reused = M.val("M10.01")
    up_ok = {k: M.upper(k)[1]["uskadd_tommer"] for k in ("lav", "verdi", "hoy")}
    out["karbonlager"] = {k: (kept[k] + reused + up_ok[k]) * dens[k] * f for k in kept}
    out["karbonlager_volum"] = {k: kept[k] + reused + up_ok[k] for k in kept}
    out["karbonlager_deler"] = {"bevart": kept["verdi"], "stolper": reused, "etasjer_uskadd": up_ok["verdi"]}
    rows_up, tot_up = M.upper()
    out["etasjer"] = {"rader": rows_up, "sum": tot_up}
    total = {k: M.val("M4.01", k) for k in ("lav", "verdi", "hoy")}
    out["biogent_brent"] = {k: total[k] * dens[k] * f for k in total}
    out["biogent_volum"] = total
    out["densitet"] = dens
    d = p["modul_d_tre_kg_m3"]
    per_t = d["verdi"] / (d["densitet_kg_m3"] / 1000)
    for key, rehab in (("S", False), ("T", True)):
        items = M.waste_items(s, M.qnew("M5.32", s), True, M.val("M10.01"), rehab)
        wood_t = sum(w["tonn"] for w in items if w["fraksjon"] == "tre")
        out["modul_d_" + key] = wood_t * per_t
        out["tre_tonn_" + key] = wood_t
    kv = M.mat["konstruksjonsvirke"]
    win = M.mat["vindu"]
    red = p["mottaker_reduksjon"]["verdi"]
    wood = M.val("M11.01") + M.val("M11.02")
    out["mottakere"] = {"tre_m3": wood, "tre": wood * kv["a13"] * red,
                        "vinduer_stk": M.val("M11.04"), "vinduer": M.val("M11.04") * win["a13"] * red}
    b30 = M.mat["betong_b30"]
    out["naturstein"] = {k: M.val("M10.02", k) * b30["a13"] * s["ombruk_red"] for k in ("verdi", "hoy")}
    out["naturstein_m3"] = {k: M.val("M10.02", k) for k in ("verdi", "hoy")}
    km = p["gravemasser_km_illustrasjon"]["verdi"]
    out["gravemasser_t"] = M.val("M8.06")
    out["gravemasser_km"] = km
    out["gravemasser_kg"] = M.val("M8.06") * km * M.tkm
    pas = [q_ for q_ in mid["S"] if q_["type"] == "påslag"]
    out["paslag_kg"] = sum(sum(q_["moduler"].values()) for q_ in pas)
    waste = [q_ for q_ in mid["S"] if q_["del"] == "avfall"]
    out["avfall_kg"] = sum(sum(q_["moduler"].values()) for q_ in waste)
    conc = [i for i in M.inp["nye_materialer"] if i["faktor"].startswith("betong")]
    out["betong_alle"] = sum(M.val(i["id"]) for i in conc)
    listed = M.inp["kjeller_betong_levert"]["rader_i_tallet"]
    out["betong_listet"] = sum(M.val(i) for i in listed)
    out["betong_ikke_listet"] = [(i["id"], M.q[i["id"]]["mengde"], M.val(i["id"]))
                                 for i in conc if i["id"] not in listed]
    out["betong_levert"] = M.inp["kjeller_betong_levert"]["verdi"]
    out["understoping_i_546"] = out["betong_levert"] - (out["betong_listet"] - M.val("M5.09"))
    stolper = [x for x in res["sens"] if x[0] == "stolper"][0][2]
    out["stolper_betong_mot_ombruk"] = stolper["t"] - mid["t"]
    return out


def coverage(M):
    covered = set(M.used)
    for key in ("utelatt", "ikke_brukt"):
        for item in M.inp[key]:
            covered.update(expand_ids(item["id"]))
    missing = [qid for qid, row in M.q.items() if row["verdi"] is not None and qid not in covered]
    for qid in missing:
        print(f"warning: {qid} in mengder.csv has a value but is neither used nor listed as omitted",
              file=sys.stderr)
    return missing


# ---------------------------------------------------------------- JSON

def rnd(x):
    if isinstance(x, float):
        return round(x, 3)
    if isinstance(x, dict):
        return {str(k): rnd(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [rnd(v) for v in x]
    return x


def to_json(M, res, ex, missing):
    def run_summary(c, r):
        keys, sub = case_b6(M, res, c)
        return {
            "R_kg": r["r"], "S_kg": r["s"], "T_kg": r["t"],
            "rehabilitering_kg": r["tema2"], "ombruk_kg": r["tema1"], "samlet_kg": r["g"],
            "samlet_A1_A5_og_C_kg": r["g_a"], "samlet_B2_B4_kg": r["g_b"],
            "samlet_kg_m2": r["g"] / M.area_t, "samlet_pst_av_R": 100 * r["g"] / r["r"],
            "driftsenergi_i_tilfellet": {k: r["g"] - v for k, v in sub.items()} or {"lik energibruk": r["g"]},
            "grunnarbeider": r["settings"]["grunn"], "grunnarbeider_mot_kanalen_kg": r["site"],
            "R_moduler": sum_modules(r["R"]["poster"]), "S_moduler": sum_modules(r["S"]),
            "T_moduler": sum_modules(r["T"]),
            "S_bygningsdeler": by_part(r["S"], M.inp["bygningsdeler"]),
            "T_bygningsdeler": by_part(r["T"], M.inp["bygningsdeler"]),
        }
    out = {
        "_om": "Lages av scripts/ombruk_klimagass.py. Enhet kg CO2e over beregningsperioden. Ikke rediger for hånd.",
        "areal_tiltak_m2": M.area_t,
        "tilfeller": {c: run_summary(c, r) for c, r in res["cases"].items()},
        "driftsenergi": {str(k): v for k, v in res["b6"].items()},
        "folsomhet": [{"gruppe": g, "tekst": t, "samlet_kg": r["g"], "R_kg": r["r"], "S_kg": r["s"], "T_kg": r["t"]}
                      for g, t, r in res["sens"]],
        "kombinasjoner": [{"tilfelle": c, "grunnarbeider": gr, "samlet_kg": r["g"], "R_kg": r["r"]}
                          for (c, gr), r in res["combos"].items()],
        "nullpunkt_nybygg_kg_m2": res["breakeven"],
        "etasjer_3_5": [{"tilfelle": c, "alternativ": alt, "R_kg": r["r"], "S_kg": r["s"], "T_kg": r["t"],
                         "rehabilitering_kg": r["tema2"], "ombruk_kg": r["tema1"], "samlet_kg": r["g"]}
                        for (c, alt), r in res["etasjer"].items()],
        "tilleggsopplysninger": ex,
        "rader_ikke_vurdert": missing,
        "poster_middels": {
            k: [{"id": p["id"], "del": p["del"], "stedsbetinget": p["stedsbetinget"], "type": p["type"],
                 "moduler": p["moduler"]} for p in res["cases"]["middels"][k]] for k in ("S", "T")},
    }
    return json.dumps(rnd(out), ensure_ascii=False, indent=1) + "\n"


# ---------------------------------------------------------------- Markdown

def to_md(M, res, ex, missing):
    p = M.p
    inp = M.inp
    C = res["cases"]
    mid, lo, hi = C["middels"], C["lav"], C["hoy"]
    periode = p["periode_ar"]["verdi"]
    b6 = res["b6"][periode]
    A = M.area_t
    parts = inp["bygningsdeler"]
    area_ref = {c: C[c]["R"]["areal"] for c in CASES}
    sv = p["kapp_svinn"]
    red_mid = p["ombruk_reduksjon"]["middels"]
    lit = inp["litteratur"]
    L = []
    w = L.append

    def gb(c):
        keys, sub = case_b6(M, res, c)
        return {k: C[c]["g"] - v for k, v in sub.items()}

    g_b6 = {c: gb(c) for c in CASES}
    mid_b6_main = g_b6["middels"][inp["energi"]["tilfeller"]["middels"][0]]
    lo_b6 = g_b6["lav"][inp["energi"]["tilfeller"]["lav"][0]]
    hi_b6 = C["hoy"]["g"] if not g_b6["hoy"] else list(g_b6["hoy"].values())[0]
    site_ids = [i["id"] for i in inp["nye_materialer"] if i.get("stedsbetinget")]

    # ---------------- heading
    w("# Klimagass: resultat av beregningen")
    w("")
    w("**Kobling:** T220.16")
    w("")
    w("Notatet er resultatet av klimagassberegningen i mulighetsstudien for ombruk og fleksibilitet i Fjordgata 30. "
      "Metoden står i `metode.md`. Hele notatet, også teksten, lages av `uv run scripts/ombruk_klimagass.py` "
      "fra mengdene i `mengder.csv`, utslippsfaktorene i `faktorer.csv` og valgene og nøkkeltallene i "
      "`beregning_inndata.json`, der hver verdi har kilde. De samme tallene står maskinlesbart i `resultat.json`. "
      "Tallene skal ikke rettes for hånd: endres en mengde eller en forutsetning, kjøres scriptet på nytt.")
    w("")
    w(f"Alle tall er i tonn CO2-ekvivalenter (t CO2e) over {periode} år, hvis ikke annet står. "
      f"«Per m²» er delt på byggets bruttoareal, {num(A)} m² (seks plan med krypkjelleren, ut til ytterveggen, rad "
      f"{p['areal_tiltak_id']['verdi']}), som også er arealet til referansebygget i middels og høyt tilfelle. Koder som M5.16 er rad-id i `mengder.csv`: "
      + ", ".join(f"{k} {v}" for k, v in ROW_PREFIX.items()) + ".")
    w("")
    w("Dato: 2026-12-20.")
    w("")

    # ---------------- 1. main result
    w("## 1. Hovedresultat")
    w("")
    w("Beregningen sammenligner tre scenarioer (metode.md, avsnitt 7.2):")
    w("")
    w("- **Referansen (R):** dagens bygg rives, og det bygges et nytt minilager med samme funksjon, med nye materialer.")
    w("- **Rehabilitering uten ombruk (S):** bygget rehabiliteres slik det er planlagt, men alt nytt kjøpes nytt, og det som tas ut, blir avfall.")
    w("- **Tiltaket (T):** rehabiliteringen med ombruket av materialer som er kartlagt.")
    w("")
    w("Gevinsten for tema 2 (rehabilitere i stedet for å rive og bygge nytt) er R − S. Gevinsten for tema 1 "
      "(ombruk av materialer) er S − T. Samlet gevinst G er R − T. Tema 3 (fleksibilitet) vises for seg og legges ikke til.")
    w("")
    w(f"**Middels tilfelle (hovedresultatet):** referansen gir {tonnes(mid['r'])} t og tiltaket {tonnes(mid['t'])} t. "
      f"Samlet gevinst for materialene er {tonnes(mid['g'])} t, eller {kgm2(mid['g'], A)} kg CO2e per m² og "
      f"{pct(100 * mid['g'] / mid['r'])} av referansen. Med driftsenergi er gevinsten {tonnes(mid_b6_main)} t med norsk "
      f"strømmiks og {tonnes(g_b6['middels']['fv_norsk'])} t med fjernvarme. Nesten hele gevinsten kommer fra at bygget "
      f"rehabiliteres.")
    w("")
    w(f"**Spennet:** samlet gevinst for materialene er {tonnes(lo['g'])} t i lavt og {tonnes(hi['g'])} t i høyt tilfelle "
      f"({kgm2(lo['g'], A)} til {kgm2(hi['g'], A)} kg/m², {pct(100 * lo['g'] / lo['r'])} til "
      f"{pct(100 * hi['g'] / hi['r'])} av referansen). Med driftsenergi etter forutsetningen i hvert tilfelle er spennet "
      f"{tonnes(lo_b6)} til {tonnes(hi_b6)} t.")
    w("")
    lo_both = res["combos"][("lav", "begge")]
    lo_sign = "positiv" if lo["g"] > 0 else "negativ"
    lo_b6_sign = "positiv" if lo_b6 > 0 else "negativ"
    w(f"**Lavt tilfelle er et ytterpunkt**, der alle forutsetninger er satt slik at gevinsten blir minst (metode.md 8). "
      f"Gevinsten er da {tonnes(lo['g'])} t for materialene, altså {lo_sign}, og {tonnes(lo_b6)} t med driftsenergi og "
      f"europeisk strømmiks, altså {lo_b6_sign}. Det krever at alt dette gjelder samtidig: et nytt minilager trenger ikke "
      f"fundamentene mot kanalen og pelene, det kan bygges med {num(area_ref['lav'])} m² i stedet for "
      f"{num(area_ref['middels'])} m² og med {num(p['nybygg_kg_m2']['lav'])} kg CO2e/m², alle mengder i rehabiliteringen "
      f"ligger i øvre ende av spennet i `mengder.csv` (kolonnen hoy), og strømmen har europeisk utslipp. Forutsetningen om "
      f"at et nybygg ikke trenger peler, går mot vurderingen i avsnitt 2.3, der et nybygg trolig måtte pelet mer av "
      f"grunnflaten enn rehabiliteringen. Regnes fundamentene mot kanalen likt i begge også i lavt tilfelle, er gevinsten "
      f"{tonnes(lo_both['g'])} t.")
    w("")

    vu = inp["valg"]["etasjer_3_5"]
    up_rows, up_tot = ex["etasjer"]["rader"], ex["etasjer"]["sum"]
    alt_mid = res["etasjer"][("middels", vu["alternativ"])]
    w(f"**3.–5. etasje:** kartleggingen viser at mye av treverket i de øverste etasjene er skadet, anslagsvis "
      + ", ".join(f"{pct(100 * x['andel'])} i {x['etasje']}" for x in up_rows)
      + f" (HRPs vurdering). Det skadde, ca. {num(up_tot['skadet'])} m³ med gulvene, må skiftes uansett. Det er ikke "
      f"avgjort om etasjene repareres på stedet eller plukkes ned og reetableres med ombruk av det uskadde, ca. "
      f"{num(up_tot['uskadd'])} m³. Hovedtilfellet er {UPPER_LABEL[vu['hovedtilfelle']]}, fordi det er det planene sier, og "
      f"fordi det gir lavest gevinst. Med {UPPER_LABEL[vu['alternativ']]} er gevinsten {tonnes(alt_mid['g'])} t i middels "
      f"tilfelle, mot {tonnes(mid['g'])} t. Valget flytter mest mellom temaene: ved nedplukking hører det uskadde til tema 1 "
      f"(ombruk), ved reparasjon til tema 2 (rehabilitering). Avsnitt 2.6 har mengdene.")
    w("")
    rows = []

    def line(label, f):
        rows.append([label] + [f(c) for c in CASES])

    line("Referansen R: riving og nytt minilager", lambda c: tonnes(C[c]["r"]))
    line("Rehabilitering uten ombruk S", lambda c: tonnes(C[c]["s"]))
    line("Tiltaket T: rehabilitering med ombruk", lambda c: tonnes(C[c]["t"]))
    line("**Tema 2: rehabilitering fremfor riving og nybygg (R − S)**", lambda c: "**" + tonnes(C[c]["tema2"]) + "**")
    line("**Tema 1: ombruk av materialer (S − T)**", lambda c: "**" + tonnes(C[c]["tema1"]) + "**")
    line("**Samlet gevinst G (R − T), materialer**", lambda c: "**" + tonnes(C[c]["g"]) + "**")
    line("– av dette bygging og riving (A1–A5, C)", lambda c: tonnes(C[c]["g_a"]))
    line("– av dette vedlikehold og utskifting (B2, B4)", lambda c: tonnes(C[c]["g_b"]))
    line("– per m², kg CO2e/m²", lambda c: kgm2(C[c]["g"], A))
    line("– i prosent av R", lambda c: pct(100 * C[c]["g"] / C[c]["r"]))
    line("G med driftsenergi, etter forutsetningen i tilfellet",
         lambda c: " / ".join(tonnes(v) for v in g_b6[c].values()) if g_b6[c] else tonnes(C[c]["g"]))
    line("– energiforsyning", lambda c: " / ".join(B6_LABEL[k] for k in g_b6[c]) if g_b6[c]
         else "lik energibruk (ΔB6 = 0)")
    line("Fundamentene mot kanalen og pelene", lambda c: "likt i begge" if C[c]["settings"]["grunn"] == "begge"
         else "bare i S og T")
    line("Referansebygget, m² bruttoareal", lambda c: num(area_ref[c]))
    line("3.–5. etasje", lambda c: UPPER_LABEL[C[c]["settings"]["etasjer"]])
    w(table(["", "Lav", "Middels", "Høy"], rows))
    w("")
    w(f"Tema 2 og G er nesten like, fordi tema 1 er lite. S og T er {tonnes(lo['t'] - mid['t'])} t høyere i lavt enn i middels "
      f"tilfelle, fordi lavt tilfelle bruker øvre ende av mengdespennene, høyere avfallsfaktor for tre og regner klasse O "
      f"som avfall. Høyt tilfelle bruker de samme mengdene som middels. Gevinsten for B2 og B4 er positiv fordi "
      f"nøkkeltallet for nybygg har {tonnes(mid['r_b'])} t vedlikehold og utskifting for hele bygget, mens rehabiliteringen "
      f"har {tonnes(mid['t_b'])} t for det som er kartlagt. B2 og B4 i nøkkeltallet gjelder en hall i én etasje, med hele "
      f"tak og fasade per m² gulv, og er trolig høyt per m² for et bygg i {num(p['plan']['verdi'])} plan.")
    w("")
    w(f"Driftsenergien er forskjellen mellom bygget etter tiltakene og et nytt minilager (avsnitt 3.6), regnet på "
      f"{num(b6['areal'])} m² for begge bygg. Det er bruksarealet etter ombyggingen som energiberegningen gjelder for, og "
      f"energitallene er per m² av det arealet, så det beholdes her. Arealet for materialene er {num(area_ref['middels'])} m² "
      f"bruttoareal ut til ytterveggen. Bruttoarealet har med ytterveggene og areal som ikke regnes som bruksareal; "
      f"kildene sier ikke hvordan forskjellen på {num(area_ref['middels'] - b6['areal'])} m² fordeler seg. Metoden bruker europeisk strømmiks i lavt tilfelle, norsk strømmiks og fjernvarme i "
      f"middels, og i høyt tilfelle samme energibruk i begge bygg, slik at driftsenergien ikke endrer gevinsten "
      f"(metode.md 4.4 og 8.1). Avsnitt 3.6 viser alle energivariantene.")
    w("")
    st = ex["stolper_betong_mot_ombruk"]
    t1_up = by_part(mid["S"], parts)["etasjer"] - by_part(mid["T"], parts)["etasjer"]
    w(f"**Tema 1, ombruk av materialer,** gir {tonnes(min(C[c]['tema1'] for c in CASES))}–"
      f"{tonnes(max(C[c]['tema1'] for c in CASES))} t. Det meste er det uskadde treverket i 3.–5. etasje, som plukkes ned "
      f"og settes opp igjen ({tonnes(t1_up)} t i middels tilfelle). Tallet er lite av tre grunner. Det bevarte tømmeret i "
      f"kjelleren og 1.–2. etasje ligger i tema 2, fordi det blir stående, og karbonlageret vises på egen linje. Gevinsten "
      f"hos mottakere av overskuddsmaterialer føres i deres regnskap, og i vårt resultat gir de bare unngått "
      f"avfallsbehandling. Og nytt konstruksjonsvirke har lavt produksjonsutslipp, så det ombruket sparer, er lite. "
      f"Stolpene av ombrukt tømmer sparer ca. {tonnes(st)} t mot betongsøyler. "
      + (f"Ombruksdelen er litt høyere i lavt enn i middels tilfelle fordi avfallsfaktoren for tre er høyere der "
         f"({num(p['avfall_kg_per_tonn']['tre']['lav'])} mot {num(p['avfall_kg_per_tonn']['tre']['middels'])} kg/t), "
         f"så unngått avfall teller mer, og fordi øvre ende av spennet for ytterveggene i 3.–5. etasje gir mer uskadd "
         f"tømmer å ombruke." if lo["tema1"] > mid["tema1"] else
         f"Ombruksdelen er lavere i lavt tilfelle fordi bare stokker i klasse N regnes som ombrukt der, selv om "
         f"avfallsfaktoren for tre er høyere ({num(p['avfall_kg_per_tonn']['tre']['lav'])} mot "
         f"{num(p['avfall_kg_per_tonn']['tre']['middels'])} kg/t) og gjør hver tonn unngått avfall mer verdt."))
    w("")
    w("**Tema 3, fleksibilitet (illustrasjon, ikke en del av G):** hver kvadratmeter som slipper å bygges fordi bygget "
      f"kan brukes til mer eller tilpasses senere, sparer {num(p['nybygg_kg_m2']['lav'])}–{num(p['nybygg_kg_m2']['hoy'])} kg CO2e, "
      f"med {num(p['nybygg_kg_m2']['middels'])} kg som middelverdi. Hvor mye areal det gjelder, og når, er ikke kjent (avsnitt 3.7).")
    w("")
    kl = ex["karbonlager"]
    w(f"**Karbonlager (for seg, ikke en del av G):** tømmeret som blir stående eller ombrukes i bygget, ca. "
      f"{num(ex['karbonlager_volum']['verdi'])} m³ med det uskadde tømmeret i 3.–5. etasje, holder på ca. {tonnes(kl['verdi'])} t CO2 "
      f"({tonnes(kl['lav'])}–{tonnes(kl['hoy'])} t). Det er biogent karbon som ble bundet før beregningsperioden, og det "
      f"trekkes ikke fra utslippene (avsnitt 3.8).")
    w("")

    # literature
    e_new = {k: b6["kwh_nytt"] * b6["faktorer"][k] for k in ("strom_norsk", "strom_eu")}
    e_after = {k: b6["kwh_etter"] * b6["faktorer"][k] for k in ("strom_norsk", "strom_eu")}
    life = {k: 100 * (mid["r"] + e_new[k] - mid["t"] - e_after[k]) / (mid["r"] + e_new[k]) for k in e_new}
    w("### 1.1 Resultatet mot litteraturen")
    w("")
    w(f"Litteraturen prosjektet viser til, oppgir at rehabilitering gir {num(lit['lav_pst'])}–{num(lit['hoy_pst'])} % "
      f"lavere livsløpsutslipp enn riving og nybygg, og at livsløpsutslippet «ofte bare» er halvparten av nybyggets "
      f"(`referanse.md:53–54`, "
      f"`:161`). Hovedresultatet her, {pct(100 * mid['g'] / mid['r'])}, ligger "
      + ("over" if 100 * mid["g"] / mid["r"] >= lit["hoy_pst"] + 0.5 else
         "i øvre ende av" if 100 * mid["g"] / mid["r"] >= lit["hoy_pst"] - 0.5 else
         "i øvre kant av" if 100 * mid["g"] / mid["r"] >= 0.75 * lit["hoy_pst"] else "innenfor")
      + " det spennet. Det har fire forklaringer:")
    w("")
    w("- **Bare materialer.** Tallene i litteraturen gjelder hele livsløpet med driftsenergi. Tas driftsenergien med i "
      f"begge scenarioene, er gevinsten {pct(life['strom_norsk'])} av livsløpsutslippet til referansen med norsk og "
      f"{pct(life['strom_eu'])} med europeisk strømmiks (driftsenergi {num(b6['levert_nytt'], 1)} og "
      f"{num(b6['levert_etter'], 1)} kWh/m² per år på {num(b6['areal'])} m²).")
    w("- **Det meste blir stående eller ombrukes.** Bæresystemet, dekkene og ytterveggene beholdes, eller plukkes ned og "
      "settes opp igjen i 3.–5. etasje, og et minilager har lite innvendige overflater og tekniske installasjoner, som "
      "holdes utenfor i begge.")
    w(f"- **Det som ikke er med, trekker gevinsten opp.** Byggeplassen ved grunnarbeidene (peling, lensing, oppstempling) og "
      f"brannsikring ut over gipsen er ikke regnet og er trolig større i rehabiliteringen.")
    bra_run = [x for x in res["sens"] if x[0] == "areal" and x[2]["settings"]["areal_ref_id"] == p["areal_referanse_id"]["folsomhet"]][0][2]
    w(f"- **Krypkjelleren er med i referansen.** Referansebygget har hele bruttoarealet, {num(area_ref['middels'])} m² i "
      f"{num(p['plan']['verdi'])} plan, og nøkkeltallet gjelder en hall i én etasje, med gulv på grunn og tak per m². "
      f"Det kan gjøre referansen høy for et bygg i flere plan (avsnitt 2.3). Med bruksarealet i søknaden, "
      f"{num(M.val(p['areal_referanse_id']['folsomhet']))} m² uten krypkjelleren, er gevinsten {tonnes(bra_run['g'])} t "
      f"({pct(100 * bra_run['g'] / bra_run['r'])}).")
    w("")

    # ---------------- 2. assumptions
    w("## 2. Forutsetninger")
    w("")
    w("### 2.1 Referansen")
    w("")
    w(f"- **Nytt minilager:** {num(area_ref['middels'])} m² bruttoareal, det samme som Fjordgata 30: "
      f"{num(p['plan']['verdi'])} plan med krypkjelleren, ut til ytterveggen (rad M1.01). I lavt tilfelle "
      f"{num(area_ref['lav'])} m² bruttoareal med samme utleibare areal, i et nytt og mer arealeffektivt minilager "
      f"(rad M1.02). Bruksarealet i søknaden, {num(M.val(p['areal_referanse_id']['folsomhet']))} m², er uten krypkjelleren "
      f"(rad M1.03) og vises som følsomhet. Nøkkeltall {num(p['nybygg_kg_m2']['lav'])}, "
      f"{num(p['nybygg_kg_m2']['middels'])} og {num(p['nybygg_kg_m2']['hoy'])} kg CO2e/m² for A1–A5, B2 og B4 over {periode} år, "
      f"hvorav A1–A5 {num(p['nybygg_a1a5_kg_m2']['lav'])}, {num(p['nybygg_a1a5_kg_m2']['middels'])} og "
      f"{num(p['nybygg_a1a5_kg_m2']['hoy'])}. Det lave tallet er Asplan Viaks isolerte hall med {num(p['nybygg_lav_takhoyde_m']['verdi'])} m takhøyde "
      f"(`referanse.md:16`), fordi referansebygget er oppvarmet. Middels og høyt er fra vurderingen i `referanse.md:153–154`. "
      f"Nøkkeltallet gjelder lagerhaller på vanlig grunn og er per m² bruttoareal, så arealbegrepene stemmer overens.")
    w(f"- **Riving:** C1 {num(p['riving_c1_kg_m2']['lav'], 1)}, {num(p['riving_c1_kg_m2']['middels'])} og "
      f"{num(p['riving_c1_kg_m2']['hoy'])} kg/m² og C2 {num(p['riving_c2_kg_m2']['verdi'], 1)} kg/m² (`referanse.md:159`), "
      f"ganget med bruttoarealet som rives, {num(M.val(p['bta_riving_id']['verdi'], 'lav'))} m² i lavt tilfelle "
      f"(aksemålene) og {num(M.val(p['bta_riving_id']['verdi']))} m² ellers (rad {p['bta_riving_id']['verdi']}). Avfallsbehandlingen av det revne bygget regnes ikke (metode.md 7.2).")
    w(f"- **Fundamentene mot kanalen og pelene** er lagt til med de samme mengdene og faktorene som i rehabiliteringen "
      f"({tonnes(mid['site'])} t), i middels og høyt tilfelle. Se 2.3.")
    w("")
    w("### 2.2 Rehabiliteringen")
    w("")
    w(f"- **Nye materialer:** mengdene i `mengder.csv` ganget med faktorene i `faktorer.csv`, uten biogent opptak (total "
      f"minus biogen, metode.md 6.2). A4 er EPD-ens verdi, eller {num(M.a4_km)} km med lastebil når EPD-en mangler A4 og "
      f"densiteten er kjent. A5 er kapp og svinn: {num(100 * sv['tre'])} % for tre og plater, {num(100 * sv['betong'])} % "
      f"for betong, armering og isolasjon, {num(100 * sv['stal'])} % for stål og elementer (metode.md 4.6). I lavt tilfelle "
      f"brukes øvre ende av spennet i `mengder.csv` (kolonnen hoy) for alle rader som har et spenn, uansett status, og "
      f"verdien for resten (metode.md 8.1). Det legges ikke noe flatt påslag på i tillegg. Høyt tilfelle bruker verdiene, "
      f"som middels.")
    w(f"- **Påslag for kjente mengder som ikke er kartlagt:** {num(100 * p['ikke_kartlagt_paslag']['verdi'])} % på nye "
      f"materialer og vedlikehold over kjelleren, i alle tilfellene ({tonnes(ex['paslag_kg'])} t i middels). Det dekker "
      f"limtre i plan 0 og 1, hovedbjelker, innlaftet tømmer, isolasjon på gavlveggene, trapper, avstiving og dører "
      f"(rad M5.35–M5.41, uten verdi), og maling av kledningen, porter og tregulv (rad M15.02, M15.04, M15.05), som ikke "
      f"har faktor. Størrelsen er vår vurdering, satt lik DiBKs påslag for manglende data.")
    w(f"- **Armeringen** ({num(M.val('M5.14'))} kg, rad M5.14) er fordelt etter volum på de armerte betongradene som er i bruk.")
    w(f"- **Vedlikehold og utskifting (B2, B4):** vinduene etter vindus-EPD-en, med levetid {p['vindu']['levetid_ar']} år, "
      f"glassinnsats skiftet etter {p['vindu']['glassinnsats_ar']} år og antall utskiftinger rundet opp. Tekking, stålplater "
      f"og kledning skiftes {num(p['ukjent_levetid_utskiftinger']['verdi'])} gang i perioden (vår vurdering, levetidene står "
      f"ikke i kildene). Maling ligger i påslaget over. B2 og B4 i S er {tonnes(sum_modules(mid['S'])['B2/B4'])} t, mot "
      f"{tonnes(mid['r_b'])} t i nøkkeltallet for nybygget.")
    w(f"- **Avfall:** levert avfall er veid (rad M7.01–M7.06), gjenstående avfall er anslått (rad M8). Avfallsbehandlingen er "
      f"fossilt utslipp per tonn fra `referanse.md` kapittel 4: tre {num(p['avfall_kg_per_tonn']['tre']['middels'])} kg/t "
      f"({num(p['avfall_kg_per_tonn']['tre']['lav'])} i lavt tilfelle), betong {num(p['avfall_kg_per_tonn']['betong']['verdi'])}, "
      f"metall {num(p['avfall_kg_per_tonn']['metall']['verdi'])}, gips {num(p['avfall_kg_per_tonn']['gips']['verdi'], 1)} og "
      f"mineralull {num(p['avfall_kg_per_tonn']['mineralull']['verdi'])}. Betong er regnet om med "
      f"{num(p['betong_densitet_t_m3']['verdi'], 2)} t/m³ og tre med {num(M.val('M13.02'), 1)} kg/m³. Transporten (C2) er "
      f"{num(p['riving_c2_kg_m2']['verdi'], 1)} kg/m² BTA, fordi avstandene til mottakene ikke er kjent (rad M9.01).")
    w(f"- **Ombruk (bare i T):** produksjonsutslippet for det ombrukte er {num(100 * (1 - red_mid))} % av et tilsvarende nytt "
      f"produkt, og {num(100 * (1 - p['ombruk_reduksjon']['hoy']))} % i høyt tilfelle (metode.md 5.2). Stokkene fra "
      "kjelleren er ombrukt på stedet: de er tatt ut, kappet og lagret i kjelleren og forlater ikke tomten, så de får ingen "
      "transport. Materialer som gis til andre, gir bare unngått avfallsbehandling i G. I lavt tilfelle regnes bare stokker i "
      "klasse N (konstruktivt ombruk) som ombrukt; klasse O (rad M11.02) er avfall også i T.")
    w("")
    w("### 2.3 Grunnarbeidene: hva som står i referansen")
    w("")
    w(f"Rehabiliteringen har store mengder ny betong, armering og stål i kjelleren og fundamentene mot kanalen. Nøkkeltallet "
      f"for nybygg gjelder lagerhaller på vanlig grunn og har med vanlig fundamentering og gulv på grunn (`referanse.md:15–16`). "
      f"Det ganges med {num(area_ref['middels'])} m² fordelt på {num(p['plan']['verdi'])} plan, så det inneholder mer gulv på grunn enn et "
      f"nybygg med samme grunnflate ville hatt. I referansen legges derfor bare det til som går ut over vanlig fundamentering "
      f"og som et nybygg på samme tomt også ville trengt: fundamentene mot kanalen og pelene. Asplan Viaks veileder sier at "
      f"nybygget i en slik sammenligning skal ha en «Tomtespesifikk vurdering av materialbruk til fundamentering» "
      f"(`AVO:159–160` (s. 58)). Post for post:")
    w("")
    rows = []
    for it in inp["nye_materialer"]:
        if it.get("grunn"):
            rows.append([it["id"], M.q[it["id"]]["mengde"], "R, S og T" if it.get("stedsbetinget") else "S og T",
                         it["grunn"]])
    rows.append([inp["grunnarbeid_utenfor_faktor"]["id"], M.q[inp["grunnarbeid_utenfor_faktor"]["id"]]["mengde"],
                 "ingen", inp["grunnarbeid_utenfor_faktor"]["grunn"]])
    rows.append(["M5.05–M5.07, M5.09, M5.10, M5.17, M5.19", "Understøping av murene, stivere, innervegger, trapp og heisgrube", "S og T",
                 "Understøpingen følger av at murene bevares; innervegger, trapp og heis har et nybygg i nøkkeltallet"])
    w(table(["Rad", "Mengde", "Regnes i", "Begrunnelse"], rows, [":---"] * 4))
    w("")
    bs = res["combos"][("middels", "bare_s")]
    ut = [x for x in res["sens"] if x[0] == "grunn" and x[2]["settings"]["grunn"] == "utenfor"][0][2]
    w(f"I middels og høyt tilfelle står fundamentene mot kanalen og pelene ({tonnes(mid['site'])} t) i begge scenarioene. "
      f"I lavt tilfelle står de bare i rehabiliteringen, fordi lavt tilfelle skal være det minst gunstige. Regnes de bare i "
      f"rehabiliteringen også i middels tilfelle, er gevinsten {tonnes(bs['g'])} t i stedet for {tonnes(mid['g'])} t. "
      f"Holdes de utenfor i begge, er gevinsten den samme i tonn, men {pct(100 * ut['g'] / ut['r'])} av en mindre referanse "
      f"mot {pct(100 * mid['g'] / mid['r'])}.")
    w("")
    w("**Hva som skiller dem:** hovedtilfellet forutsetter at et nybygg på tomten trenger like mye fundamentering mot kanalen "
      "som rehabiliteringen. Det kan være for lite, fordi et nybygg trolig måtte pelet mer av grunnflaten, eller for mye, "
      "hvis nybygget ble trukket bort fra kanalen. Kildene gir ikke grunnlag for å prosjektere et nybygg på tomten.")
    w("")
    w("### 2.4 Rader som utelukker hverandre")
    w("")
    w("- **Stolpene under brygga:** ombrukt rundtømmer fra kjelleren (rad M10.01) er valgt, fordi det er valget i "
      "`rehabilitering_mot_nytt.md:108`. Betongsøyler (rad M5.12), som kjellergrunnlaget regner med, er følsomhet.")
    w("- **Stålplatene på langveggene:** ikke avklart (`rehabilitering_mot_nytt.md:255`). Hovedtilfellet regner hele "
      "platearealet som nytt (rad M5.33), og dagens plater som metall til gjenvinning. At platene beholdes (rad M15.06), er "
      "følsomhet. Plater gitt til andre (rad M11.03) er ikke regnet, fordi det ikke er avklart.")
    w("")
    w("### 2.5 Betongmengden i kjelleren")
    w("")
    w(f"Betongradene i `mengder.csv` er til sammen {num(ex['betong_alle'], 0)} m³, mens kjellergrunnlaget oppgir «ca. "
      f"{num(ex['betong_levert'])} m³» levert (`prosjektering/kjeller/mengder.md:33`). Det tallet omfatter plata, renseskiktet, "
      f"tennene, ytterveggene, deleveggene, trapperommet, fundamentene mot kanalen og understøpingen. Disse radene er ikke med "
      f"i det og forklarer det meste av forskjellen:")
    w("")
    w(table(["Rad", "Mengde", "m³"], [[i, t, num(v, 1)] for i, t, v in ex["betong_ikke_listet"]]))
    w("")
    w(f"Radene tallet {num(ex['betong_levert'])} m³ lister opp, gir {num(ex['betong_listet'], 0)} m³ med understøpingen "
      f"av sydveggen ({num(M.val('M5.09'))} m³, rad M5.09). Tallet {num(ex['betong_levert'])} svarer til ca. "
      f"{num(ex['understoping_i_546'], 0)} m³ understøping. Restavviket på ca. {num(ex['betong_listet'] - ex['betong_levert'], 0)} m³ "
      f"ligger trolig i understøpingen, som er endret flere ganger, men kildene sier det ikke. Beregningen bruker radene i "
      f"`mengder.csv`, som er det høyeste tallet.")
    w("")

    w("### 2.6 3.–5. etasje: reparasjon eller nedplukking")
    w("")
    w(f"Kartleggingen viser at mye av treverket i 3.–5. etasje er skadet. Andelen per etasje er "
      f"HRPs vurdering ved prosjekteringsgruppelederen (formidlet av byggherren 2026-12-20) og ikke målt element for element. Tilstandsanalysen fra 2023 beskriver "
      f"bindingsverket i 4. og 5. etasje som til dels sterkt angrepet av fukt og råte. Tømmeret er bjelker, dragere og "
      f"søyler fra modellen (IFC) og ytterveggene regnet som lafteveggene (`../stokker.md`, avsnitt 5.1). Gulv og dekker "
      f"er treverk fra modellen, modellert som massive skiver, så volumet kan være for høyt (rad M16).")
    w("")
    rows = []
    for x in up_rows:
        rows.append([x["etasje"], num(x["tommer"], 1), num(x["gulv"], 1), pct(100 * x["andel"]), num(x["skadet"], 1),
                     num(x["uskadd"], 1), num(x["uskadd_tommer"], 1)])
    rows.append(["**Sum**", "**" + num(up_tot["tommer"], 1) + "**", "**" + num(up_tot["gulv"], 1) + "**",
                 pct(100 * up_tot["skadet"] / (up_tot["tommer"] + up_tot["gulv"])), "**" + num(up_tot["skadet"], 1) + "**",
                 "**" + num(up_tot["uskadd"], 1) + "**", "**" + num(up_tot["uskadd_tommer"], 1) + "**"])
    w(table(["Etasje", "Tømmer, m³", "Gulv og dekker, m³", "Skadet andel", "Skadet, m³", "Uskadd, m³",
             "Herav uskadd tømmer, m³"], rows))
    w("")
    wt = up_tot["skadet"] * M.dens_wood_waste
    w(f"I begge alternativene skiftes det skadde, {num(up_tot['skadet'])} m³, med like mye nytt konstruksjonsvirke, og det "
      f"skadde leveres som treavfall til energigjenvinning, ca. {num(wt)} t. Alternativene skiller seg i det uskadde, "
      f"{num(up_tot['uskadd'])} m³:")
    w("")
    w(f"- **Reparasjon på stedet:** det uskadde blir stående og regnes som bevart, med null produksjonsutslipp. Det "
      f"hører til tema 2 (rehabilitering).")
    w(f"- **Nedplukking og reetablering:** etasjene plukkes ned, og det uskadde settes opp igjen. Det regnes som ombruk "
      f"i bygget med {num(100 * (1 - red_mid))} % av produksjonsutslippet for nytt konstruksjonsvirke og uten transport, "
      f"fordi det ikke forlater tomten. Det hører til tema 1 (ombruk). I S kjøpes like mye nytt, og det uskadde blir "
      f"avfall (metode.md 7.2).")
    w("")
    w(f"Det uskadde tømmeret, {num(up_tot['uskadd_tommer'])} m³, er med i karbonlageret i begge alternativene, fordi det "
      f"blir i bygget. Gulvene er ikke med i karbonlageret, som før. Planene fra juni 2026 sier at etasjene plukkes ned "
      f"og reetableres (`referat/2026-06-11_referat_statusmote_tbrt.md:41`, `bakgrunn/2026-06-01_arbeidsbeskrivelse.md:140`), "
      f"men byggherren opplyser at det ikke er avgjort. Nedplukking er hovedtilfellet, fordi det gir lavest gevinst. "
      f"Det nye bjelkelaget i 2.–5. etasje (rad M5.21) og påslaget for kjente mengder som ikke er kartlagt, er regnet i "
      f"begge alternativene. Ved nedplukking kan noe av det uskadde bli ødelagt under demonteringen; det er ikke regnet.")
    w("")
    rows = []
    for alt in (vu["hovedtilfelle"], vu["alternativ"]):
        for key, lab in (("t", "T"), ("tema2", "Tema 2 (R − S)"), ("tema1", "Tema 1 (S − T)"), ("g", "G")):
            rows.append([f"{UPPER_LABEL[alt].capitalize()}" + (" *" if alt == vu["hovedtilfelle"] else "") + f": {lab}"]
                        + [tonnes(res["etasjer"][(c, alt)][key]) for c in CASES])
        rows.append([f"{UPPER_LABEL[alt].capitalize()}: G, kg CO2e/m²"] + [kgm2(res["etasjer"][(c, alt)]["g"], A) for c in CASES])
    w(table(["t CO2e", "Lav", "Middels", "Høy"], rows))
    w("")
    w("* = hovedtilfellet. R er den samme i begge alternativene.")
    w("")

    # ---------------- 3. tables
    w("## 3. Tabeller")
    w("")
    w("### 3.1 Utslipp per livsløpsmodul, middels tilfelle")
    w("")
    rm, sm_, tm = sum_modules(mid["R"]["poster"]), sum_modules(mid["S"]), sum_modules(mid["T"])
    rows = [[MODULE_LABEL[k], tonnes(rm[k]), tonnes(sm_[k]), tonnes(tm[k])] for k in MODULES]
    rows.append(["**Sum**", "**" + tonnes(mid["r"]) + "**", "**" + tonnes(mid["s"]) + "**", "**" + tonnes(mid["t"]) + "**"])
    rows.append(["Per m², kg CO2e/m²", kgm2(mid["r"], A), kgm2(mid["s"], A), kgm2(mid["t"], A)])
    w(table(["Modul", "R", "S", "T"], rows))
    w("")
    w("Referansen er nøkkeltall per m², så A1–A5 for nybygget står samlet under A1–A3. Fundamentene mot kanalen i R er "
      "fordelt på modulene som i S. S og T skiller seg bare i det som ombrukes (det uskadde treverket i 3.–5. etasje og "
      "stolpene) og i avfallet, så kolonnene er nesten like.")
    w("")
    w(table(["Referansen i middels tilfelle", "t CO2e"],
            [[q["tekst"], tonnes(sum(q["moduler"].values()))] for q in mid["R"]["poster"]]))
    w("")
    w("### 3.2 Rehabiliteringen per bygningsdel, middels tilfelle")
    w("")
    bp_s, bp_t = by_part(mid["S"], parts), by_part(mid["T"], parts)
    rows = [[parts[k], tonnes(bp_s[k]), tonnes(bp_s[k] - bp_t[k])] for k in parts]
    rows.append(["**Sum**", "**" + tonnes(mid["s"]) + "**", "**" + tonnes(mid["tema1"]) + "**"])
    w(table(["Bygningsdel", "S", "S − T (ombruk)"], rows))
    w("")
    w("T er S minus siste kolonne. Gevinsten for tema 2 kan ikke deles på bygningsdeler, fordi referansen er et nøkkeltall "
      "for hele bygget.")
    w("")
    w("### 3.3 Nye materialer og vedlikehold per mengderad, middels tilfelle (S)")
    w("")
    rows = []
    for q in mid["S"]:
        if q["del"] == "avfall":
            continue
        mo = q["moduler"]
        rows.append([q["id"], q["tekst"], parts[q["del"]].split(":")[0].split(" (")[0],
                     "ja" if q["stedsbetinget"] else "", tonnes(mo["A1-A3"]), tonnes(mo["A4"]), tonnes(mo["A5"]),
                     tonnes(mo["B2/B4"]), tonnes(sum(mo.values()))])
    w(table(["Rad", "Mengde", "Bygningsdel", "Også i R", "A1–A3", "A4", "A5", "B2, B4", "Sum"], rows,
            [":---", ":---", ":---", ":---"] + ["---:"] * 5))
    w("")
    w("«+M5.14» er armeringen i den betongraden. «Også i R» = fundamentene mot kanalen og pelene, som i middels og høyt "
      "tilfelle også står i referansen.")
    w("")
    w("### 3.4 Faktorer som er brukt")
    w("")
    rows = []
    for k, mt in M.mat.items():
        rows.append([mt["materiale"], mt["epd"], mt["enhet"], num(mt["a13"], 3 if abs(mt["a13"]) < 10 else 1),
                     num(mt["a4"], 3 if abs(mt["a4"]) < 1 else 2) + ("" if mt["a4_src"] == "EPD" else f" ({mt['a4_src']})"),
                     num(100 * mt["svinn"]) + " %", ("+ " + num(100 * mt["paslag"]) + " %") if mt["paslag"] else "",
                     mt["begrunnelse"]])
    w(table(["Materiale", "EPD", "Per", "A1–A3", "A4", "Kapp og svinn", "Påslag", "Valg"], rows,
            [":---", ":---", ":---", "---:", "---:", "---:", "---:", ":---"]))
    w("")
    w("A1–A3 og A4 er i kg CO2e per enhet, uten biogent opptak. Faktoren for armering og faktoren for stålplater er utløpt. "
      "Gipsfaktoren er eldre enn NS 3720 tillater (metode.md 3.3) og har påslag.")
    w("")
    w("### 3.5 Avfall fra rehabiliteringen, middels tilfelle")
    w("")
    s_mid = mid["settings"]
    witems = M.waste_items(s_mid, M.qnew("M5.32", s_mid), s_mid["plater"] == "plater_nye", M.val("M10.01"), False)
    t_ids = {q["id"] for q in M.waste_items(s_mid, M.qnew("M5.32", s_mid), s_mid["plater"] == "plater_nye",
                                            M.val("M10.01"), True)}
    rows = []
    for x in witems:
        amount = (num(x["tonn"], 1) + " t") if x["tonn"] is not None else (num(x["stk"]) + " stk")
        rows.append([x["id"], x["tekst"], x["fraksjon"].replace("_", " "), amount, tonnes(x["kg"]),
                     "ja" if x["id"] in t_ids else "nei, ombrukes"])
    w(table(["Rad", "Avfall", "Behandling som", "Mengde", "C3, C4 (t CO2e)", "Avfall i T?"], rows,
            [":---", ":---", ":---", "---:", "---:", ":---"]))
    w("")
    ov = [a for a in inp["avfall"] if a.get("overlapp")]
    w(f"I tillegg kommer transport (C2) med {num(p['riving_c2_kg_m2']['verdi'], 1)} kg/m² BTA, likt i S og T. Avfallet fra "
      f"rehabiliteringen gir til sammen {tonnes(ex['avfall_kg'])} t, som er lite sammenlignet med de nye materialene. "
      + " ".join(f"Rad {a['id']} kan overlappe rad {a['overlapp']}, fordi noe av det kan være levert alt; det er regnet to "
                 f"ganger (forsiktig)." for a in ov))
    w("")
    w("### 3.6 Driftsenergi")
    w("")
    e = inp["energi"]
    w(f"Bygget etter tiltakene har netto energibehov {num(b6['netto_etter'], 1)} kWh/m² og netto levert energi "
      f"{num(b6['levert_etter'], 1)} kWh/m² per år (tiltakspakke 1, energikartleggingen). Et nytt minilager får kontorsonen "
      f"({num(b6['kontor'])} m²) på energirammen for kontor, {num(e['tek_kontor_kwh_m2']['verdi'])} kWh/m², og resten uten "
      f"romoppvarming, med {num(b6['lager_kwh_m2'], 1)} kWh/m² til varmtvann, vifter, belysning og teknisk utstyr. Det tallet er "
      f"et anslag: det er snittet for hele bygget før tiltak, fordi energikartleggingen ikke gir tall per sone eller etter "
      f"tiltak. Netto energibehov regnes om til levert energi med samme forhold som for bygget etter tiltakene. Begge bygg "
      f"regnes på {num(b6['areal'])} m².")
    w("")
    rows = [
        ["Netto energibehov, nytt minilager, kWh/m² per år", num(b6["netto_nytt"], 1)],
        ["Levert energi, nytt minilager, kWh/m² per år", num(b6["levert_nytt"], 1)],
        ["Levert energi, bygget etter tiltakene, kWh/m² per år", num(b6["levert_etter"], 1)],
        ["Forskjell, kWh/m² per år", num(b6["delta_kwh_m2"], 1)],
        [f"Forskjell over {periode} år for {num(b6['areal'])} m², MWh", num(b6["kwh"] / 1000, 0)],
    ]
    for k in B6_KEYS:
        rows.append([f"ΔB6, {B6_LABEL[k]} ({num(b6['faktorer'][k], 3)} kg CO2e/kWh), t CO2e", tonnes(b6["kg"][k])])
    w(table(["", "Verdi"], rows))
    w("")
    w("En positiv ΔB6 betyr at bygget etter tiltakene bruker mer energi enn et nytt minilager, og den trekkes fra gevinsten. "
      "Med fjernvarme er forskjellen regnet som varme. Fjernvarmefaktoren er et eksempel for et typisk anlegg, ikke Trondheim "
      "(`referanse.md:117–119`).")
    w("")
    w("G minus ΔB6 for alle energivariantene. Tallet metoden bruker i hvert tilfelle, er markert med *. I høyt tilfelle "
      "bruker metoden samme energibruk i begge bygg, altså G uendret; de andre tallene i den kolonnen er følsomhet.")
    w("")
    rows = []
    for k in B6_KEYS:
        rows.append([B6_LABEL[k]] + [tonnes(C[c]["g"] - b6["kg"][k]) + (" *" if k in g_b6[c] else "") for c in CASES])
    rows.append(["lik energibruk (ΔB6 = 0)"] + [tonnes(C[c]["g"]) + (" *" if not g_b6[c] else "") for c in CASES])
    w(table(["Energiforsyning", "Lav", "Middels", "Høy"], rows))
    w("")
    w("**Tålegrense:** hvor mye mer levert energi bygget etter tiltakene kan bruke enn et nytt minilager før gevinsten for "
      "materialene er spist opp (metode.md 4.4), i kWh/m² per år:")
    w("")
    rows = []
    for c in CASES:
        r = C[c]
        rows.append([CASE_LABEL[c]] + [num(r["g"] / (b6["areal"] * periode * b6["faktorer"][k]), 0) for k in B6_KEYS])
    w(table(["Tilfelle", "Strøm, norsk", "Strøm, europeisk", "Fjernvarme, norsk", "Fjernvarme, europeisk"], rows))
    w("")
    w(f"Til sammenligning er forskjellen som er regnet, {num(b6['delta_kwh_m2'], 1)} kWh/m². Negative tall betyr at "
      f"gevinsten for materialene alt er negativ.")
    w("")
    w("### 3.7 Fleksibilitet og flerbruk (tema 3), illustrasjon")
    w("")
    w("Gevinsten er unngått nybygg per m² areal som ikke må bygges, med nøkkeltallet for nybygg (metode.md 7.3). Arealene "
      "under er tenkte eksempler, ikke beregnet resultat, og legges ikke til G.")
    w("")
    rows = [["Per m² areal som ikke må bygges, kg CO2e/m²"] + [num(p["nybygg_kg_m2"][c]) for c in CASES]]
    for ill in inp["fleksibilitet"]["illustrasjoner"]:
        a_ = ill.get("areal_m2") or M.val(ill["areal_id"])
        rows.append([f"{ill['tekst']}: {num(a_)} m², t CO2e"] + [tonnes(a_ * p["nybygg_kg_m2"][c]) for c in CASES])
    w(table(["", "Lav", "Middels", "Høy"], rows))
    w("")
    w("### 3.8 Utenfor G: biogent karbon, modul D og ombruk hos mottakere")
    w("")
    dn = ex["densitet"]
    rows = [
        [f"Karbonlager i tømmer som blir stående eller ombrukes i bygget (kjeller og 1.–2. etasje "
         f"{num(ex['karbonlager_deler']['bevart'])} m³, stolpene {num(ex['karbonlager_deler']['stolper'], 1)} m³ og det uskadde "
         f"i 3.–5. etasje {num(ex['karbonlager_deler']['etasjer_uskadd'])} m³), {num(ex['karbonlager_volum']['verdi'])} m³ "
         f"({num(ex['karbonlager_volum']['lav'])}–{num(ex['karbonlager_volum']['hoy'])}), tørr densitet "
         f"{num(dn['verdi'])} kg/m³ ({num(dn['lav'], 1)}–{num(dn['hoy'])})",
         tonnes(ex["karbonlager"]["verdi"]), f"{tonnes(ex['karbonlager']['lav'])}–{tonnes(ex['karbonlager']['hoy'])}"],
        [f"Biogent CO2 som ville blitt frigjort om alt tømmeret i bygget ble brent i referansen, "
         f"{num(ex['biogent_volum']['verdi'])} m³ ({num(math.floor(ex['biogent_volum']['lav'] + 0.5))}–"
         f"{num(math.floor(ex['biogent_volum']['hoy'] + 0.5))})",
         tonnes(ex["biogent_brent"]["verdi"]), f"{tonnes(ex['biogent_brent']['lav'])}–{tonnes(ex['biogent_brent']['hoy'])}"],
        [f"Modul D, energiutnyttelse av treavfall i S ({num(ex['tre_tonn_S'], 0)} t)", tonnes(ex["modul_d_S"]), ""],
        [f"Modul D, energiutnyttelse av treavfall i T ({num(ex['tre_tonn_T'], 0)} t)", tonnes(ex["modul_d_T"]), ""],
        [f"Unngått nyproduksjon hos mottakere: {num(ex['mottakere']['tre_m3'], 1)} m³ tømmer som konstruksjonsvirke",
         tonnes(ex["mottakere"]["tre"]), ""],
        [f"Unngått nyproduksjon hos mottakere: {num(ex['mottakere']['vinduer_stk'])} vinduer", tonnes(ex["mottakere"]["vinduer"]), ""],
    ]
    w(table(["Linje", "t CO2 / CO2e", "Spenn"], rows))
    w("")
    w(f"Karbonlageret og det biogene CO2-et er i tonn CO2, regnet med {num(p['biogent_co2_per_kg']['verdi'], 2)} kg CO2 per "
      f"kg tørt tre (`referanse.md:127`). Densiteten er ikke målt. Modul D er negativ fordi energien fra brent tre erstatter "
      f"annen energi. Ombruket hos mottakere er regnet med {num(100 * p['mottaker_reduksjon']['verdi'])} % av utslippet for "
      f"et nytt produkt og hører til mottakerens regnskap (metode.md 5.3).")
    w("")

    # ---------------- 4. sensitivity
    w("## 4. Følsomhet")
    w("")
    w(f"Tabellen endrer én forutsetning om gangen fra middels tilfelle (G = {tonnes(mid['g'])} t). R og T er utslippene i "
      f"referansen og tiltaket med endringen, G = R − T.")
    w("")
    rows = []
    for g, label, r in res["sens"]:
        b = res["b6"][r["settings"]["periode"]]
        rows.append([label, tonnes(r["r"]), tonnes(r["t"]), tonnes(r["g"]), tonnes(r["g"] - mid["g"]),
                     tonnes(r["g"] - b["kg"]["strom_norsk"]), tonnes(r["g"] - b["kg"]["strom_eu"])])
    w(table(["Endring", "R", "T", "G", "Endring i G", "G − ΔB6, strøm norsk", "G − ΔB6, strøm europeisk"], rows))
    w("")
    w("### 4.1 Hva som betyr mest")
    w("")
    groups = {}
    for g, label, r in res["sens"]:
        groups.setdefault(g, []).append(abs(r["g"] - mid["g"]))
    group_label = {"areal": "Arealet i referansen", "nybygg": "Nøkkeltallet for nybygg",
                   "grunn": "Fundamentene mot kanalen og pelene", "mengder": "Mengdene i rehabiliteringen",
                   "riving": "Riving", "bta": "Bruttoarealet som rives", "stolper": "Stolpene", "plater": "Stålplatene",
                   "ombruk": "Regelen for ombruk", "avfall": "Avfall", "levetid": "Utskifting av tekking og fasader",
                   "periode": "Beregningsperioden", "driftsenergi": "Driftsenergien med europeisk strømmiks",
                   "etasjer": "3.–5. etasje: reparasjon i stedet for nedplukking"}
    ranked = sorted([(max(v), k) for k, v in groups.items()] + [(b6["kg"]["strom_eu"], "driftsenergi")], reverse=True)
    for i, (d, k) in enumerate(ranked[:5], 1):
        w(f"{i}. **{group_label[k]}:** endrer G med opptil {tonnes(d)} t ({pct(100 * d / mid['g'])} av G i middels tilfelle).")
    w("")
    per = [x for x in res["sens"] if x[0] == "periode"][0][2]
    b60 = res["b6"][per["settings"]["periode"]]
    w(f"Beregningsperioden betyr lite for materialene ({tonnes(per['g'] - mid['g'])} t med {per['settings']['periode']} år), "
      f"fordi nøkkeltallet for nybygg er regnet for {periode} år og forskjellen mot {per['settings']['periode']} år er liten for nybygg "
      f"(`referanse.md:26`). Den betyr mer for driftsenergien: med europeisk strømmiks {tonnes(b6['kg']['strom_eu'])} t "
      f"over {periode} år og {tonnes(b60['kg']['strom_eu'])} t over {per['settings']['periode']} år.")
    w("")
    w("### 4.2 Når blir gevinsten negativ?")
    w("")
    rows = []
    for c in CASES:
        for grunn, gl in (("begge", "likt i begge"), ("bare_s", "bare i S og T")):
            r = res["combos"][(c, grunn)]
            mark = " *" if C[c]["settings"]["grunn"] == grunn else ""
            rows.append([CASE_LABEL[c] + mark, gl, tonnes(r["g"])] + [tonnes(r["g"] - b6["kg"][k]) for k in B6_KEYS])
    w(table(["Tilfelle", "Fundamentene mot kanalen", "G, materialer", "Strøm, norsk", "Strøm, europeisk",
             "Fjernvarme, norsk", "Fjernvarme, europeisk"], rows, [":---", ":---"] + ["---:"] * 5))
    w("")
    w("* = forutsetningen tilfellet bruker. De fire siste kolonnene er G minus driftsenergien.")
    w("")
    neg = []
    for c in CASES:
        for grunn, gl in (("begge", "fundamentene mot kanalen likt i begge"),
                          ("bare_s", "fundamentene mot kanalen bare i rehabiliteringen")):
            r = res["combos"][(c, grunn)]
            if r["g"] < 0:
                neg.append(f"{CASE_ADJ[c]} tilfelle med {gl}, også uten driftsenergi")
            else:
                ks = [B6_SHORT[k] for k in B6_KEYS if r["g"] - b6["kg"][k] < 0]
                if ks:
                    neg.append(f"{CASE_ADJ[c]} tilfelle med {gl}, når driftsenergien regnes med "
                               + (", ".join(ks[:-1]) + " eller " + ks[-1] if len(ks) > 1 else ks[0]))
    w(("Gevinsten for materialer og driftsenergi samlet blir negativ i disse kombinasjonene: " + "; ".join(neg) + ".") if neg else
      "Gevinsten er positiv i alle kombinasjonene i tabellen.")
    w("")
    be = res["breakeven"]
    w(f"I middels tilfelle må nøkkeltallet for nybygg ned i ca. {num(be['begge'])} kg/m² "
      f"({num(be['begge_lavt_areal'])} kg/m² med referansearealet {num(area_ref['lav'])} m²) før gevinsten for materialene "
      f"blir null. Regnes fundamentene mot kanalen bare i rehabiliteringen, er nullpunktet ca. {num(be['bare_s'])} kg/m² "
      f"({num(be['bare_s_lavt_areal'])} kg/m² med {num(area_ref['lav'])} m²). Nøkkeltallene som er brukt, er "
      f"{num(p['nybygg_kg_m2']['lav'])}–{num(p['nybygg_kg_m2']['hoy'])} kg/m².")
    w("")

    # ---------------- 5. proxies and omissions
    w("## 5. Stedfortredere og det som er utelatt")
    w("")
    w("### 5.1 Stedfortredere")
    w("")
    rows = []
    for it in inp["nye_materialer"]:
        if it.get("stedfortreder"):
            rows.append([it["id"], M.q[it["id"]]["mengde"], M.mat[it["faktor"]]["materiale"], it["stedfortreder"]])
    for it in inp["avfall"] + inp["ombruk_hos_andre"]:
        if it.get("stedfortreder"):
            rows.append([it["id"], M.q[it["id"]]["mengde"], it.get("fraksjon", it.get("erstatter")).replace("_", " "),
                         it["stedfortreder"]])
    rows.append(["M5.22, M5.23", "Gipsplater", f"gipsplate + {num(100 * M.mat['gips']['paslag'])} %",
                 M.mat["gips"]["begrunnelse"]])
    w(table(["Rad", "Mengde", "Brukt faktor", "Begrunnelse"], rows, [":---", ":---", ":---", ":---"]))
    w("")
    w("B45 M40 og betong for støp under vann har trolig høyere utslipp enn B35 M40, så utslippet i rehabiliteringen er "
      "trolig noe for lavt for de radene. Det samme gjelder gipsfaktoren, som er gammel. Avvikene er ikke anslått og "
      "er ikke dekket av noe påslag: påslaget for kjente mengder som ikke er kartlagt, gjelder manglende mengder, ikke "
      "faktorer.")
    w("")
    w("### 5.2 Utelatt")
    w("")
    fill = {
        "PASLAG": f"Dekket av påslaget for kjente mengder som ikke er kartlagt ({tonnes(ex['paslag_kg'])} t i middels)",
        "AVFALL": f"Ikke anslått. Alt kartlagt avfall i rehabiliteringen gir {tonnes(ex['avfall_kg'])} t, så dette er trolig lite",
        "GRAVEMASSER": f"{num(ex['gravemasser_t'])} t masser gir ca. {tonnes(ex['gravemasser_kg'])} t per "
                       f"{num(ex['gravemasser_km'])} km transport (`faktorer.csv:178`; avstanden er et anslag). Annet avfall "
                       f"er dekket av nøkkeltallet for C2",
        "NATURSTEIN": f"Erstatter steinen like mye ny betong (B30), øker gevinsten for ombruk med ca. "
                      f"{tonnes(ex['naturstein']['verdi'])} t ({tonnes(ex['naturstein']['hoy'])} t med "
                      f"{num(ex['naturstein_m3']['hoy'])} m³). Ikke regnet, fordi det ikke er avklart hva steinen erstatter",
    }
    rows = [[u["id"], u["hva"], u["hvorfor"], fill.get(u["vurdering"], u["vurdering"])] for u in inp["utelatt"]]
    w(table(["Rad", "Hva", "Hvorfor", "Vurdering"], rows, [":---", ":---", ":---", ":---"]))
    w("")
    w("Boder og tekniske installasjoner (ventilasjon, sprinkler, el, heis) holdes utenfor i begge scenarioene, fordi de er "
      "like (metode.md 4.2).")
    w("")
    w("### 5.3 Rader i mengdetabellen som ikke er brukt")
    w("")
    rows = [[u["id"], u["hvorfor"]] for u in inp["ikke_brukt"]]
    rows += [[qid, "**Ikke vurdert.** Raden har verdi, men er verken brukt eller begrunnet utelatt"] for qid in missing]
    w(table(["Rad", "Hvorfor"], rows, [":---", ":---"]))
    w("")

    # ---------------- 6. choices
    w("## 6. Alternativer og valg")
    w("")
    hp = M.mat["hulprofil"]
    plates = [x for x in res["sens"] if x[0] == "plater"][0][2]
    etg = [x for x in res["sens"] if x[0] == "etasjer"][0][2]
    rows = [
        ["Areal", f"{num(area_ref['middels'])} m² bruttoareal for bygget og referansebygget, med krypkjelleren",
         f"{num(M.val(p['areal_referanse_id']['folsomhet']))} m² bruksareal i søknaden (uten krypkjelleren), "
         f"{num(b6['areal'])} m² i energikartleggingen, 6 × 500 m² etter arkitekten",
         f"G {tonnes(bra_run['g'])} t med {num(M.val(p['areal_referanse_id']['folsomhet']))} m²",
         "Hele bygget ut til ytterveggen, der mye av arbeidet er gjort (byggherren 2026-12-20). Nøkkeltallet er per m² "
         "bruttoareal"],
        ["Referansebygget i lavt tilfelle", f"{num(area_ref['lav'])} m² bruttoareal, samme utleibare areal",
         "Samme andel av det nye arealet som før", "Lavere R i lavt tilfelle",
         "Arealet er regnet som bruttoareal i kilden (65 % og 85 % utleibart), så det passer med nøkkeltallet og gir det "
         "minst gunstige ytterpunktet"],
        ["3.–5. etasje", UPPER_LABEL[vu["hovedtilfelle"]].capitalize(), UPPER_LABEL[vu["alternativ"]],
         f"G {tonnes(etg['g'] - mid['g'])} t høyere med reparasjon",
         "Ikke avgjort. Planene fra juni 2026 sier nedplukking, og det gir lavest gevinst (avsnitt 2.6)"],
        ["Fundamentene mot kanalen og pelene", "I referansen i middels og høyt tilfelle, med de samme mengdene",
         "Bare i rehabiliteringen (brukt i lavt tilfelle); utenfor i begge",
         f"G {tonnes(mid['g'])} t mot {tonnes(bs['g'])} t i middels tilfelle",
         "Et nybygg på samme tomt trenger fundamentering mot kanalen; «Tomtespesifikk vurdering av materialbruk til "
         "fundamentering» (`AVO:159–160`). Avsnitt 2.3"],
        ["Karet, tennene og ytterveggene mot muren", "Bare i rehabiliteringen", "Også i referansen",
         "Lavere G", "Gulv på grunn og vanlig fundamentering er i nøkkeltallet; resten følger av at muren bevares"],
        ["Kjente mengder uten verdi", f"Påslag {num(100 * p['ikke_kartlagt_paslag']['verdi'])} % i alle tilfellene",
         "Bare i lavt tilfelle", f"S {tonnes(ex['paslag_kg'])} t høyere i middels", "Lik behandling av vedlikehold og "
         "bygningsdeler som nøkkeltallet for nybygg har med"],
        ["Utskifting av tekking, stålplater og kledning", f"{num(p['ukjent_levetid_utskiftinger']['verdi'])} gang i perioden",
         "Ingen utskifting", "Høyere S", "Nøkkeltallet for nybygg har B2 og B4"],
        ["Nøkkeltall nybygg, lavt", f"{num(p['nybygg_kg_m2']['lav'])} kg/m², isolert hall",
         "Lavverdien i `referanse.md:154`, uisolert hall", "Høyere R i lavt tilfelle",
         "Referansebygget er oppvarmet"],
        ["Stolpene under brygga", "Ombrukt rundtømmer", "Betongsøyler", f"T {tonnes(ex['stolper_betong_mot_ombruk'])} t høyere med betong",
         "`rehabilitering_mot_nytt.md:108`"],
        ["Stålplatene", "Nye plater", "Platene beholdes", f"G {tonnes(plates['g'] - mid['g'])} t høyere om de beholdes",
         "Ikke avklart; det forsiktige valget i `mengder.csv`"],
        ["B45 og undervannsbetong", "B35 M40", "Holdes utenfor", "Trolig noe for lavt utslipp i S",
         "Høyeste betongfaktor i `faktorer.csv`"],
        ["Tekking", "Stålplater for tak som stedfortreder", "Holdes utenfor", "Høyere S",
         "Et tak av stålplater er et mulig valg, og det er den eneste takfaktoren"],
        ["Hulprofiler for pelene", f"{hp['epd']} ({num(hp['a13'], 2)} kg/kg)",
         f"{inp['faktorer']['hulprofil']['alternativ_epd']} ({num(hp['a13_alternativ'], 2)} kg/kg)", "Høyere S",
         "Den høyeste av to EPD-er"],
        ["Gips", f"Gammel EPD med {num(100 * M.mat['gips']['paslag'])} % påslag", "Uten påslag", "Høyere S",
         "Data eldre enn NS 3720 tillater (metode.md 3.3)"],
        ["Avfallstransport (C2)", "Nøkkeltall per m² BTA", "Per tonn-km", "Samme C2 i S og T",
         "Avstandene er ikke kjent (rad M9.01)"],
        ["Avfallsbehandling av tre i lavt tilfelle", f"{num(p['avfall_kg_per_tonn']['tre']['lav'])} kg/t",
         f"{num(p['avfall_kg_per_tonn']['tre']['middels'])} kg/t", "Lavere G i lavt tilfelle",
         "Høyere utslipp fra avfallet i rehabiliteringen gir lavere gevinst"],
        ["Beregningsperiode", f"{periode} år, {p['periode_ar']['folsomhet']} år som egen følsomhet",
         f"{p['periode_ar']['folsomhet']} år i høyt tilfelle", "Ingen",
         "Lengre periode øker vedlikeholdet i S mer enn nøkkeltallet for nybygg, så den gir ikke høyere gevinst"],
        ["Vinduer", f"Levetid {p['vindu']['levetid_ar']} år, glassinnsats etter {p['vindu']['glassinnsats_ar']} år, B2 skalert",
         "B2 og B4 fra EPD-en uten skalering", "Høyere S", "EPD-en gjelder vindu uten aluminiumskledning"],
        ["Energi i minilagersonen i nytt bygg", f"{num(b6['lager_kwh_m2'], 1)} kWh/m², uten romoppvarming",
         "Rammen for lett industri", "Driftsenergien trekker gevinsten ned", "Metode.md 4.4. Tallet er et anslag"],
        ["Fjernvarme", "Forskjellen i energi regnet som varme", "Fordeling på strøm og varme fra energiberegningen",
         "Usikker", "Fordelingen etter tiltak er ikke kartlagt (rad M14.04)"],
    ]
    w(table(["Valg", "Valgt", "Valgt bort", "Konsekvens", "Begrunnelse"], rows, [":---"] * 5))
    w("")
    w("## Kilder")
    w("")
    w("`metode.md` (metoden og kildeforkortelsene), `mengder.csv` (mengdene, omtalt med rad-id), `faktorer.csv` (EPD-ene), "
      "`referanse.md` (nøkkeltall for nybygg, riving, avfall, strøm og biogent karbon), `beregning_inndata.json` (valg og "
      "nøkkeltall med kilde per verdi), `bakgrunn/enova/energikartlegging_v2/energikartlegging_v2.md` (energi), "
      "`../rehabilitering_mot_nytt.md` (status for valgene), `../stokker.md` (tømmeret og 3.–5. etasje) og "
      "`prosjektering/kjeller/mengder.md:33` (levert betong).")
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="print ok if resultat.json and resultat.md match what the script makes")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    M, res = calculate()
    ex = extras(M, res)
    md_probe = to_md(M, res, ex, [])  # registers every row the note reads
    missing = coverage(M)
    out = {OUT_JSON: to_json(M, res, ex, missing), OUT_MD: to_md(M, res, ex, missing) if missing else md_probe}
    if args.check:
        stale = [str(f) for f, text in out.items()
                 if not f.exists() or f.read_text(encoding="utf-8") != text]
        if stale:
            print("not up to date: " + ", ".join(stale))
            sys.exit(1)
        print("ok")
        return
    for f, text in out.items():
        f.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {OUT_JSON} and {OUT_MD}")
    for c in CASES:
        r = res["cases"][c]
        print(f"{c}: R {r['r'] / 1000:.0f} t, S {r['s'] / 1000:.0f} t, T {r['t'] / 1000:.0f} t, "
              f"G {r['g'] / 1000:.0f} t ({100 * r['g'] / r['r']:.0f} %), rehab {r['tema2'] / 1000:.0f}, "
              f"reuse {r['tema1'] / 1000:.2f}, ground works {r['settings']['grunn']}")


if __name__ == "__main__":
    main()
