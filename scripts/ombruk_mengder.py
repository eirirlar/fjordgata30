"""Quantities for the climate gas calculation in the reuse study: writes mengder.csv.

Reads the machine-readable sources directly and the rest from mengder_inndata.json, so every
number is stated in one place:

- prosjektering/ombruk/klimagass/mengder_inndata.json: parameters and the order of the rows.
  A row is either written out there, or a placeholder {"beregnes": key} filled in here.
- timber: the functions in scripts/stokker_klassifisering.py (stokker.json, the sheet from Drive
  2026-12-20, the IFC results), checked against prosjektering/ombruk/stokker.csv
- prosjektering/ombruk/avfall/franzefoss.csv: weighed waste per fraction
- prosjektering/kjeller/beregninger/*.json: cellar quantities, dead load before and after
- prosjektering/ombruk/klimagass/faktorer.csv: material names and densities

Usage:
    uv run scripts/ombruk_mengder.py           # write mengder.csv and the date line in mengder.md
    uv run scripts/ombruk_mengder.py --check   # print "ok" if both are up to date with the sources
"""

import argparse
import csv
import io
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stokker_klassifisering as sk  # noqa: E402

DIR = Path("prosjektering/ombruk/klimagass")
INPUT_JSON = DIR / "mengder_inndata.json"
OUT_CSV = DIR / "mengder.csv"
FACTORS_CSV = DIR / "faktorer.csv"
STOKKER_CSV = Path("prosjektering/ombruk/stokker.csv")
STOKKER_MD = Path("prosjektering/ombruk/stokker.md")
FRANZEFOSS_CSV = Path("prosjektering/ombruk/avfall/franzefoss.csv")
CALC = "prosjektering/kjeller/beregninger"
OUT_MD = DIR / "mengder.md"
# every file in the cellar basis the table depends on, JSON read here or in stokker_klassifisering.py,
# and the markdown files cited in mengder_inndata.json
CELLAR_SOURCES = [f"{CALC}/{n}" for n in (
    "egenvekt_ifc.json", "egenvekt_ifc_resultat.json", "egenvekt_for_resultat.json", "egenvekt_etter.json",
    "understoping_resultat.json", "delevegger_resultat.json", "trappegang_resultat.json",
    "fundamenter_kanal_resultat.json", "kantsone_resultat.json", "soyler_maal_resultat.json", "beregninger.md")] + [
    "prosjektering/kjeller/mengder.md", "prosjektering/kjeller/antakelser.md", "prosjektering/kjeller/kilder.md"]
G = 9.81

COLUMNS = ["id", "gruppe", "mengde", "materiale", "verdi", "enhet", "lav", "hoy", "status", "kilde", "forutsetning"]
GROUPS = {"bevart", "ombrukt i bygget", "ombruk hos andre", "erstattes/nytt", "eksisterende bygg",
          "avfall levert", "avfall gjenstående", "transport", "areal", "driftsenergi", "3.–5. etasje"}
STATUSES = {"målt", "beregnet fra modell/tegning", "anslag", "ikke kartlagt"}
MEASURED, MODEL, ESTIMATE = "målt", "beregnet fra modell/tegning", "anslag"
BEARING, OTHER, UNFIT, KEEP = sk.CLASS_BEARING, sk.CLASS_OTHER, sk.CLASS_NONE, sk.CATEGORY_KEEP
SK_REF = "scripts/stokker_klassifisering.py"


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def num(x):
    """Format a number for the CSV: integers without decimals, else at most two decimals."""
    if x == "" or x is None:
        return ""
    x = float(x)
    if abs(x) >= 1000:
        x = round(x)
    elif abs(x) >= 100:
        x = round(x, 1)
    else:
        x = round(x, 2)
    if x == int(x):
        return str(int(x))
    return f"{x}".rstrip("0").rstrip(".")


def nb(x, dec=1):
    """Norwegian number in prose (decimal comma, thin grouping)."""
    s = f"{x:,.{dec}f}".replace(",", " ").replace(".", ",")
    return s


def md_line(path, needle, after=None):
    started = after is None
    for i, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        started = started or after in line
        if started and needle in line:
            return i
    sys.exit(f"{path}: '{needle}' not found")


def row(gruppe, mengde, materiale, verdi, enhet, status, kilde, forutsetning, lav="", hoy=""):
    return {"gruppe": gruppe, "mengde": mengde, "materiale": materiale, "verdi": verdi, "enhet": enhet,
            "lav": lav, "hoy": hoy, "status": status, "kilde": kilde, "forutsetning": forutsetning}


# ---------------------------------------------------------------- sources

class Sources:
    def __init__(self):
        inp = load_json(INPUT_JSON)
        self.p = {k: v for k, v in inp["parametre"].items()}
        self.entries = inp["mengder"]
        self.keyed = {e["key"]: e for e in self.entries if "key" in e}
        self.factors = list(csv.DictReader(FACTORS_CSV.open(encoding="utf-8")))
        self.materials = {r["materiale"] for r in self.factors}
        self.ifc_in = load_json(f"{CALC}/egenvekt_ifc.json")
        self.ifc_res = load_json(f"{CALC}/egenvekt_ifc_resultat.json")
        self.before = load_json(f"{CALC}/egenvekt_for_resultat.json")
        self.after = load_json(f"{CALC}/egenvekt_etter.json")
        self.timber_kN = self.ifc_in["densitet_kN_m3"]["Tre"]
        self.concrete_kN = self.ifc_in["densitet_kN_m3"]["Betong"]
        self.load_timber()

    def par(self, key, field="verdi"):
        v = self.p[key].get(field)
        return self.p[key]["verdi"] if v is None else v

    def pkilde(self, *keys):
        return "; ".join(self.p[k]["kilde"] for k in keys)

    def density(self, material):
        vals = {r["densitet_kg_m3"] for r in self.factors if r["materiale"] == material and r["densitet_kg_m3"]}
        if len(vals) != 1:
            sys.exit(f"{FACTORS_CSV}: expected one density for '{material}', found {vals}")
        return float(vals.pop())

    def after_post(self, name):
        for p in self.after["poster"]:
            if p["post"].startswith(name):
                return p
        sys.exit(f"egenvekt_etter.json: post '{name}' not found")

    def post_area(self, post):
        """Floor area (m2) times storeys for a post given in kPa."""
        areas = self.after["sone_areal_m2"]
        return sum(areas[z] * len(storeys) for z, storeys in post["etasjer"].items())

    def load_timber(self):
        sheet = sk.load_sheet()
        logs = sk.load_cellar_logs(sheet)
        self.cellar, _ = sk.build_cellar(logs)
        with STOKKER_CSV.open(encoding="utf-8") as f:
            on_disk = {r["id"]: float(r["volum_anslag_m3"]) for r in csv.DictReader(f)}
        if on_disk != {r["id"]: r["volum_anslag_m3"] for r in self.cellar}:
            sys.exit(f"{STOKKER_CSV} differs from scripts/stokker_klassifisering.py; run that script first")
        ifc_table = sk.parse_ifc_table()
        vol, cnt, walls, sill = sk.ifc_volumes()
        inputs = sk.ifc_inputs()
        self.survey = sk.parse_survey_2023()
        self.lines = sk.build_lines(ifc_table, vol, cnt, walls, sill, inputs, self.survey, self.cellar)
        counts, _, _, _ = sk.sheet_shares(sheet)
        self.alloc = sk.allocate(self.lines, counts, self.cellar)
        self.line = {ln["key"]: ln for ln in self.lines}

    def by_class(self, cls):
        v = sum(a[cls]["v"] for a in self.alloc.values())
        lo = sum(a[cls]["lo"] for a in self.alloc.values())
        hi = sum(a[cls]["hi"] for a in self.alloc.values())
        return v, lo, hi


def stokker_ref(text, after=None):
    return f"prosjektering/ombruk/stokker.md:{md_line(STOKKER_MD, text, after)} (scripts/stokker_klassifisering.py)"


def upper_table_ref():
    """Lines of the table for the 3rd-5th floor in stokker.md (inside the etasjer_3_5 markers)."""
    a = md_line(STOKKER_MD, "| Etasje | Bjelker og dragere")
    b = md_line(STOKKER_MD, "| **Sum** |", "BEGIN:etasjer_3_5")
    return f"prosjektering/ombruk/stokker.md:{a}–{b} (scripts/stokker_klassifisering.py)"


# ---------------------------------------------------------------- computed rows

def areal_bygg(s):
    n, a = s.par("plan"), s.par("grunnflate_m2")
    lo = n * s.par("akse_lengde_m") * s.par("akse_bredde_m")
    return [row("areal", "Bygget og referansebygget: bruttoareal ut til ytterveggen, krypkjelleren og 1.–5. etasje", "",
                n * a, "m²", ESTIMATE, s.pkilde("grunnflate_m2", "plan", "akse_lengde_m"),
                f"{n} plan × grunnflaten ca. {nb(a, 0)} m², ut til der ytterveggen er eksponert mot luft (byggherren "
                f"2026-12-20). Arealet for hele bygget, med krypkjelleren, der mye av arbeidet er gjort. Lav: aksemålene "
                f"{nb(s.par('akse_lengde_m'))} × {nb(s.par('akse_bredde_m'))} m = {nb(lo / n)} m² per plan. Utvendige mål er "
                "ikke påsatt tegningene. Nøkkeltallene for nybygg er per m² bruttoareal, så arealbegrepene stemmer.",
                lav=lo, hoy=n * a)]


def areal_ref_b(s):
    v = s.par("fleks_lager_m2") / s.par("fleks_andel_lager") + s.par("fleks_kontor_m2") / s.par("fleks_andel_kontor")
    return [row("areal", "Referansebygg i lavt tilfelle: nytt minilager med samme utleibare areal (bruttoareal)", "", v, "m²",
                ESTIMATE, s.pkilde("fleks_lager_m2", "fleks_andel_lager"),
                f"{nb(s.par('fleks_lager_m2'))} m² lager ÷ {nb(s.par('fleks_andel_lager'), 2)} + "
                f"{nb(s.par('fleks_kontor_m2'))} m² kontor ÷ {nb(s.par('fleks_andel_kontor'), 2)}. Forholdstallene er "
                "andelen utleibart av bruttoarealet i et nytt, rasjonelt minilager (fleksibilitet.md:171), så arealet er "
                "bruttoareal, som nøkkeltallet. Forholdstallene er anslag. Lavt tilfelle i metoden.")]


def areal_unngatt(s):
    a, b = s.keyed["areal_bra_soknad"]["verdi"], s.keyed["areal_kontor_2023"]["verdi"]
    return [row("areal", "Unngått nytt areal: bruksarealet i søknaden minus kontorprosjektet fra 2023", "", a - b, "m²",
                ESTIMATE, "prosjektering/ombruk/fleksibilitet.md:138, :144",
                f"{nb(a, 0)} − {nb(b, 0)} m², begge bruksareal. Illustrasjon utenfor hovedresultatet. Arvet usikkerhet fra "
                "ca.-tallet 2 250 m².")]


def areal_bta(s):
    v = s.par("plan") * s.par("bta_per_plan_m2")
    return [row("areal", "Til sammenligning: bruttoareal etter arkitekten, 500 m² per etasje", "", v, "m²", ESTIMATE,
                s.pkilde("bta_per_plan_m2", "eksisterende_bebyggelse_m2"),
                f"{s.par('plan')} plan × {s.par('bta_per_plan_m2')} m² per etasje. Kilden sier ikke hvordan 500 m² er regnet, "
                f"og tallet er lavere enn grunnflaten. Lav: {s.par('eksisterende_bebyggelse_m2')} m² eksisterende bebyggelse i "
                "søknadsskjemaet (arealbegrep ikke oppgitt). Brukes ikke i beregningen.",
                lav=s.par("eksisterende_bebyggelse_m2"))]


def eksisterende_tommer(s):
    v = sum(ln["v"] for ln in s.lines)
    lo = sum(ln["v_low"] for ln in s.lines)
    hi = sum(ln["v_high"] for ln in s.lines)
    t = v * s.timber_kN / G
    return [row("eksisterende bygg", "Tømmer i bygget før uttaket i 2026, samlet (står, tatt ut og lagret)", "", v, "m³",
                ESTIMATE, stokker_ref("| **Sum** | | | | **"),
                f"Summen av elementtypene i stokker.md avsnitt 5.1: modell (IFC) for søyler og bjelker, anslag for "
                f"lafteveggene (areal fra 2023 × 0,20 m) og det som er tatt ut. Ca. {nb(t, 0)} tonn med "
                f"{nb(s.timber_kN)} kN/m³. Bjelkevolumet er en nedre grense.", lav=lo, hoy=hi)]


def ifc_sum(s, materials, zones=("kjeller", "landkar")):
    v = kn = 0.0
    for e in s.ifc_res["elementer"]:
        if e["materiale"] in materials and e["sone"] in zones:
            v += e["volum_m3"]
            kn += e["vekt_kN"]
    return v, kn / G


def eksisterende_betong(s):
    v, t = ifc_sum(s, {"Betong"})
    return [row("eksisterende bygg", "Betong i vanger, søyler og pilarer fra 1980- og 1990-tallet", "", t, "tonn", MODEL,
                f"{CALC}/egenvekt_ifc_resultat.json (materiale «Betong», sonene kjeller og landkar)",
                f"{nb(v)} m³ i IFC-modellen (SAAHA 2023) × {nb(s.concrete_kN, 0)} kN/m³. Blir stående i tiltaket. "
                "Små skiver ved labankene (uavklart i egenvekt_for_resultat.json) er ikke med. Søylefundamentene i "
                "kjelleren som brytes ut, står også under gjenstående avfall.")]


def eksisterende_stal(s):
    v, t = ifc_sum(s, {"Stål", "Stål - Overflatebehandlet"})
    return [row("eksisterende bygg", "Stål i bjelker og søyler (HEA og HUP fra 1980-tallet)", "", t * 1000, "kg", MODEL,
                f"{CALC}/egenvekt_ifc_resultat.json (materiale «Stål»)",
                f"{nb(v, 2)} m³ i IFC-modellen. Blir stående og brannbeskyttes. Strekkstagene er ikke modellert.")]


def densitet_lufttorr(s):
    return [row("eksisterende bygg", "Densitet for gammelt tømmer, lufttørt, brukt i kjellergrunnlaget", "",
                s.timber_kN / G * 1000, "kg/m³", ESTIMATE, f"{CALC}/egenvekt_ifc.json (densitet_kN_m3.Tre)",
                f"{nb(s.timber_kN)} kN/m³, furu og gran med tillegg for fukt og spiker. Brukes for vekt, ikke for karbonlageret.")]


BEVART_LINES = ["soyler_etasjer", "limtre", "stolper_kjeller_landkar", "bjelker_etasjer", "bjelker_landkar", "laft"]


def bevart_tommer(s):
    out = []
    for key in BEVART_LINES:
        ln = s.line[key]
        a = s.alloc[key][KEEP]
        status = ESTIMATE if "anslag" in ln["src"] else MODEL
        extra = []
        if ln.get("count"):
            extra.append(f"{ln['count']} stk")
        if ln.get("lm"):
            extra.append(f"{nb(ln['lm'], 0)} lm")
        note = f"{ln['status']}. Kilde i stokker.md: {ln['src']}."
        if extra:
            note = f"{', '.join(extra)}. " + note
        if key == "laft":
            note += (f" Areal ca. {nb(ln['area'], 0)} m² (U1 og andelen for 1.–2. etasje av arealet fra 2023) × 0,20 m "
                     "(spenn 0,15–0,25 m). Veggene i 3.–5. etasje står i gruppe M16.")
        if key == "bjelker_etasjer":
            note += " Nytt bjelkelag kommer i tillegg (egen rad)."
        out.append(row("bevart", f"Tømmer som blir stående: {ln['name']}", "", a["v"], "m³", status,
                       stokker_ref(f"| {ln['name']} |"), note, lav=a["lo"] if a["lo"] != a["v"] else "",
                       hoy=a["hi"] if a["hi"] != a["v"] else ""))
    return out


def upper_lines(s):
    return [ln for ln in s.lines if ln.get("upper")]


def etasjer_3_5(s):
    out = []
    ref = upper_table_ref()
    for ln in upper_lines(s):
        st = ln["storey"]
        out.append(row("3.–5. etasje", f"{st}: tømmer i bjelker, dragere, søyler og yttervegger", "konstruksjonsvirke",
                       ln["v"], "m³", ESTIMATE, ref,
                       f"Bjelker og dragere {nb(ln['beams_v'])} m³ og søyler {nb(ln['columns_v'])} m³ fra modellen (IFC). "
                       f"Yttervegger {nb(ln['walls_v'])} m³ som lafteveggene: ca. {nb(ln['wall_area'], 0)} m² × 0,20 m "
                       "(spenn 0,15–0,25 m). Ikke avgjort om etasjen repareres på stedet eller plukkes ned og reetableres.",
                       lav=ln["v_low"], hoy=ln["v_high"]))
        out.append(row("3.–5. etasje", f"{st}: gulv og dekker av tre", "konstruksjonsvirke", ln["floors_v"], "m³", MODEL,
                       f"{ref}; {CALC}/egenvekt_ifc_resultat.json (IfcSlab, «Konstruksjonsvirke - Gulv» og «Dekke»)",
                       "Treverk, ikke tømmer, men skiftes på samme måte. Skivene er modellert massive "
                       "(egenvekt_ifc.json), så volumet kan være for høyt." + (
                           " Med «Dekke», som bare finnes i 3. etasje." if st.startswith("3") else "")))
        out.append(row("3.–5. etasje", f"{st}: andel av treverket som er skadet", "", ln["share"], "andel", ESTIMATE,
                       f"{sk.DAMAGED_SHARE_SRC}; {SK_REF} (DAMAGED_SHARE)",
                       "Gjelder tømmeret og gulvene. Kartlagt, men ikke målt element for element. Støttes av "
                       "tilstandsanalysen 2023 (bakgrunn/2023-11-01_tilstandsanalyse_nivaa1.txt:1413–1414, :1466–1467, :3354)."))
    return out


def candidates(s):
    sub = [r for r in s.cellar if r["klasse"] == BEARING]
    return sub, sum(r["volum_anslag_m3"] for r in sub)


def ombruk_stolper(s):
    sub, v_all = candidates(s)
    mean = v_all / len(sub)
    n = s.survey["posts_to_replace"]
    s.posts_v = n * mean
    return [row("ombrukt i bygget", "Rundtømmer fra kjelleren brukt som stolper i de ytre stolperekkene under brygga",
                "konstruksjonsvirke", s.posts_v, "m³", ESTIMATE,
                f"{stokker_ref('Stolper som skal skiftes, beregnet i 2023')}; {STOKKER_CSV.as_posix()}",
                f"{n} stolper (tilstandsanalysen 2023) × gjennomsnittlig anslått volum for de {len(sub)} kandidatene "
                f"({nb(mean, 3)} m³). Antallet er ikke endelig. Erstatter like stort volum nytt konstruksjonsvirke "
                f"(anslag). Høy: alle kandidatene i kjelleren brukes i bygget. Kjellergrunnlaget regner med "
                f"betongsøyler i de samme stolperekkene (egen rad): beregningen skal bruke én av dem.",
                lav=s.posts_v, hoy=v_all)]


def ombruk_andre_tommer(s):
    v, lo, hi = s.by_class(BEARING)
    vo, loo, hio = s.by_class(OTHER)
    return [
        row("ombruk hos andre", "Tømmer i klassen bærende ombruk som ikke brukes som stolper i bygget",
            "konstruksjonsvirke", v - s.posts_v, "m³", ESTIMATE, stokker_ref("| bærende ombruk (kandidat) |", "BEGIN:bygg_klasser"),
            "Kjellerstokkene og de løse stokkene i klasse N, minus stolpene i bygget. Ikke avklart om det brukes i "
            "bygget (f.eks. innlafting), gis bort eller blir avfall (strategi.md).",
            lav=max(lo - s.posts_v, 0), hoy=hi - s.posts_v),
        row("ombruk hos andre", "Tømmer i klassen annen ombruk (uten bærende funksjon)", "", vo, "m³", ESTIMATE,
            stokker_ref("| annen ombruk |", "BEGIN:bygg_klasser"),
            "Klasse O. Produktet det erstatter, er ikke kjent. Ikke avklart om det brukes i bygget eller gis bort.",
            lav=loo, hoy=hio),
    ]


def avfall_tommer_k(s):
    v, lo, hi = s.by_class(UNFIT)
    return [row("avfall gjenstående", "Tømmer som ikke er egnet til ombruk (klasse K)", "", v, "m³", ESTIMATE,
                stokker_ref("| ikke egnet |", "BEGIN:bygg_klasser"),
                "Leveres som trevirke. Del av de løse stokkene kan alt være levert til Franzefoss i november 2026, så "
                "raden kan overlappe levert rent trevirke.", lav=lo, hoy=hi)]


# cellar

def kjeller_tenner(s):
    d = load_json(f"{CALC}/understoping_resultat.json")
    s.teeth = d["tenner_ved_veggene"]["betong_tenner_m3"]
    return [row("erstattes/nytt", "Kjeller: tenner mot glidning, B45", "betong (ferdigbetong, B35)", s.teeth, "m³", MODEL,
                f"{CALC}/understoping_resultat.json (tenner_ved_veggene.betong_tenner_m3); prosjektering/kjeller/mengder.md:152",
                "Ti tenner, 0,75 m dype, bare i alternativ B. Armert.")]


def kjeller_delevegger(s):
    s.walls = load_json(f"{CALC}/delevegger_resultat.json")["vegger"]["sum_betong_m3"]
    return [row("erstattes/nytt", "Kjeller: delevegger 250 mm (V-03)", "betong (ferdigbetong, B35)", s.walls, "m³", MODEL,
                f"{CALC}/delevegger_resultat.json (vegger.sum_betong_m3); prosjektering/kjeller/mengder.md:259",
                "Endeveggene på lagerblokkene (ca. 11 m³) kan bli lettvegger (opsjon).")]


def stair_volumes():
    d = load_json(f"{CALC}/trappegang_resultat.json")
    return d["valgt"], d["alternativer"][d["valgt"]]["volumer_m3"]


def kjeller_trappegang(s):
    chosen, v = stair_volumes()
    s.stair = v["karplate_m3"] + v["vegger_m3"] + v["plataa_betong_m3"] + v["trapp_betong_m3"] + v["kant_og_fortykning_m3"]
    return [row("erstattes/nytt", "Kjeller: trappegangen mot nordøst (karplate, vegger, platå, nedre trapp)",
                "betong (ferdigbetong, B35)", s.stair, "m³", MODEL,
                f"{CALC}/trappegang_resultat.json (alternativer.«{chosen}».volumer_m3); prosjektering/kjeller/mengder.md:288",
                "Karplate, vegger, platå, trapp og kant med fortykning. Øvre trapp er ikke med.")]


def xps_trappegang(s):
    chosen, v = stair_volumes()
    x = v["utstoping_m3"] + v["plataa_xps_m3"] + v["trapp_xps_m3"]
    return [row("erstattes/nytt", "Kjeller: XPS 500 i trappegangen (under karplata, platået og trappa)", "XPS", x, "m³",
                MODEL, f"{CALC}/trappegang_resultat.json (alternativer.«{chosen}».volumer_m3); prosjektering/kjeller/mengder.md:279, :286, :287",
                "I alternativet som er valgt, er utstøpingen under karplata XPS. Faktoren er per m² ved 34 mm: "
                "m³ ÷ 0,034 gir m² (densitet 28,5 kg/m³ i EPD-en).")]


def kjeller_fundamenter_kanal(s):
    d = load_json(f"{CALC}/fundamenter_kanal_resultat.json")["plate_landkar"]
    return [row("erstattes/nytt", "Fundamentene mot kanalen: plate 0,3 m og kantbjelke (F-02), betong som tåler støp under vann",
                "betong (ferdigbetong, B35)", d["betong_i_alt_m3"], "m³", MODEL,
                f"{CALC}/fundamenter_kanal_resultat.json (plate_landkar.betong_i_alt_m3); prosjektering/kjeller/mengder.md:184–185",
                f"Plate {nb(d['betong_plate_m3'])} m³ og kantbjelke {nb(d['betong_kantbjelke_m3'])} m³. "
                "Undervannsbetong har ingen egen faktor.")]


def kn_volume(s, post_name, zone):
    p = s.after_post(post_name)
    return p["kN"][zone] / s.concrete_kN, p


def betongsoyler_brygga(s):
    s.columns, p = kn_volume(s, "Nye betongsøyler under brygga", "landkar")
    return [row("erstattes/nytt", "Nye betongsøyler i de ytre stolperekkene under brygga", "betong (ferdigbetong, B35)",
                s.columns, "m³", ESTIMATE, f"{CALC}/egenvekt_etter.json (post «{p['post']}»)",
                f"{nb(p['kN']['landkar'], 0)} kN ÷ {nb(s.concrete_kN, 0)} kN/m³: 5 × 0,4 × 0,4 × 2,5 m (antatt). Sluttrapportene "
                "sier ombrukt rundtømmer i stedet (raden for stolper av ombrukt tømmer): beregningen skal bruke én av dem.",
                lav=0, hoy=s.columns)]


def heissjakt(s):
    s.shaft, p = kn_volume(s, "Heissjakt i betong", "kjeller")
    return [row("erstattes/nytt", "Heissjakt i betong fra 1. etasje til over 5. etasje", "betong (ferdigbetong, B35)",
                s.shaft, "m³", ESTIMATE, f"{CALC}/egenvekt_etter.json (post «{p['post']}»); prosjektering/kjeller/antakelser.md:108",
                f"{nb(p['kN']['kjeller'], 0)} kN ÷ {nb(s.concrete_kN, 0)} kN/m³. 200 mm vegg, ca. 10,7 m senterlinje (AN77). "
                "Betongklassen er ikke valgt.")]


def armering_kjeller(s):
    flagged = [e for e in s.entries if e.get("armert")]
    base = [(e["verdi"], e["lav"] or e["verdi"], e["hoy"] or e["verdi"], e["mengde"]) for e in flagged]
    for v in (s.teeth, s.walls, s.stair, s.shaft, s.columns):
        base.append((v, v, v, ""))
    v = sum(b[0] for b in base)
    lo = sum(b[1] for b in base)
    hi = sum(b[2] for b in base)
    k = s.par("armering_kg_per_m3")
    return [row("erstattes/nytt", "Armering i kjelleren og heissjakta", "armeringsstål", v * k, "kg", ESTIMATE,
                f"{s.pkilde('armering_kg_per_m3')}; prosjektering/kjeller/mengder.md:148, :153, :230, :260, :289",
                f"{nb(v)} m³ armert betong (bunnplate, tenner, yttervegger, delevegger, trappegang, heisgrube, heissjakt og "
                f"betongsøyler) × {k} kg/m³. Lav: alternativ A og {s.par('armering_kg_per_m3', 'lav')} kg/m³. Høy: "
                f"{s.par('armering_kg_per_m3', 'hoy')} kg/m³. Understøping, renseskikt og utstøping er uarmert. "
                "Armeringen i fundamentene mot kanalen står for seg.",
                lav=lo * s.par("armering_kg_per_m3", "lav"), hoy=hi * s.par("armering_kg_per_m3", "hoy"))]


def peler(s):
    """Steel in the piles, read from the cellar results alone (the design is still changing)."""
    d = load_json(f"{CALC}/kantsone_resultat.json")["peler"]
    kg_m = d["tverrsnitt"]["kg_per_m"]
    v = d["stal_tonn"] * 1000
    cases = {clay: c["antall_med_spiss_paa"] for clay, c in d["leire"].items()}
    case_kg = {clay: c["pelemeter"] * kg_m for clay, c in cases.items()}
    lo, hi = min([v, *case_kg.values()]), max([v, *case_kg.values()])
    span = ", ".join(f"{clay} {nb(c['antall'], 0)} peler / {nb(c['pelemeter'], 0)} m" for clay, c in cases.items())
    tv = d["tverrsnitt"]
    name = (f"Stålrørspeler Ø{nb(tv['diameter_m'] * 1000, 0)}×{nb(tv['vegg_mm'])} mm under plata i en sone på "
            f"{nb(d['sone_m'])} m mot kanalen")
    return [row("erstattes/nytt", name, "konstruksjonsstål (hulprofiler)",
                v, "kg", ESTIMATE,
                f"{CALC}/kantsone_resultat.json (peler.stal_tonn, peler.antall, peler.lengde_m, peler.sone_m, peler.tverrsnitt, "
                "peler.leire.*.antall_med_spiss_paa)",
                f"Valgt: {d['antall']} peler × {nb(d['lengde_m'])} m = {nb(d['pelemeter'], 0)} pelemeter, rør "
                f"Ø{nb(d['tverrsnitt']['diameter_m'] * 1000, 0)}×{nb(d['tverrsnitt']['vegg_mm'])} ({nb(kg_m)} kg/m). "
                f"Lav og høy er det minste og største av valget og antallet peler med spissen på samme kote for hver "
                f"leire ({span}) × {nb(kg_m)} kg/m. Overslag, leira er ikke målt, og kjellergrunnlaget endrer seg. "
                "Faktoren gjelder kaldformede hulprofiler.", lav=lo, hoy=hi)]


def xps_kjeller(s):
    t = s.par("xps_tykkelse_m")
    a, a_hi = s.par("xps_under_plata_m2"), s.par("xps_under_plata_m2", "hoy")
    e, e_lo = s.par("xps_kant_m2"), s.par("xps_kant_m2", "lav")
    g = s.par("xps_glidesjikt_m2")
    return [row("erstattes/nytt", "Kjeller: XPS under plata, kantisolasjon og glidesjikt mot muren", "XPS",
                (a + e + g) * t, "m³", MODEL, s.pkilde("xps_under_plata_m2", "xps_kant_m2", "xps_glidesjikt_m2", "xps_tykkelse_m"),
                f"({a} + {e} + {g}) m² × {t * 1000:.0f} mm. Lav: kantisolasjon {e_lo} m² (A). Høy: {a_hi} m² under plata (A). "
                "Faktoren er per m² ved 34 mm: m³ ÷ 0,034 gir m².",
                lav=(a + e_lo + g) * t, hoy=(a_hi + e + g) * t)]


# above the cellar

def bjelkelag(s):
    p = s.after_post("Nytt bjelkelag")
    area = s.post_area(p)
    v = p["kPa"] / s.timber_kN * area
    return [row("erstattes/nytt", "Nytt bjelkelag i 2.–5. etasje, i tillegg til rundåsene", "konstruksjonsvirke", v, "m³",
                ESTIMATE, f"{CALC}/egenvekt_etter.json (post «{p['post']}»); prosjektering/kjeller/antakelser.md:108",
                f"{nb(p['kPa'], 2)} kPa ÷ {nb(s.timber_kN)} kN/m³ × {nb(area, 0)} m² (sonene × etasjene). Lastantakelse i "
                "kjellergrunnlaget (halvparten av dagens bjelkelag), ikke prosjektert. Lav og høy er skjønn: halvparten og "
                "det dobbelte. Kan bli limtre.", lav=v / 2, hoy=2 * v)]


def gips_etasjeskillere(s):
    p = s.after_post("Brannbeskyttelse av etasjeskillerne")
    area = s.post_area(p)
    n = s.par("gips_lag")
    return [row("erstattes/nytt", "Gipsplater som brannbeskyttelse under etasjeskillerne i 1.–5. etasje", "gipsplate",
                area * n, "m²", ESTIMATE, f"{CALC}/egenvekt_etter.json (post «{p['post']}»); {s.pkilde('gips_lag')}",
                f"{nb(area, 0)} m² himling × {n} lag. Lekter er ikke med. Gipsfaktoren i faktorer.csv er utløpt (2014).")]


def columns_all(s):
    """Timber columns in 1st-5th floor: the 1st-2nd floor line plus the columns in the upper storeys."""
    ln = s.line["soyler_etasjer"]
    up = upper_lines(s)
    return (ln["v"] + sum(u["columns_v"] for u in up), ln["lm"] + sum(u["columns_lm"] for u in up),
            ln["count"] + sum(u["columns_n"] for u in up))


def gips_soyler(s):
    ln = s.line["soyler_etasjer"]
    vol, lm, _ = columns_all(s)
    side = math.sqrt(vol / lm)
    n = s.par("gips_lag")
    v = 4 * side * lm * n
    return [row("erstattes/nytt", "Gipsplater som brannbeskyttelse rundt tømmersøylene i 1.–5. etasje", "gipsplate", v, "m²",
                ESTIMATE, f"{stokker_ref('| ' + ln['name'] + ' |')}; {upper_table_ref()}; {s.pkilde('gips_lag')}",
                f"{nb(lm, 0)} lm søyler × omkrets for en kvadratisk innkassing med samme tverrsnitt som snittet "
                f"({nb(side * 1000, 0)} mm side) × {n} lag. Lav: halvparten av søylene trenger det (skjønn). RIB: "
                "brannbeskyttes avhengig av lastnivå og dimensjon.", lav=v / 2, hoy=v)]


def soyler_reetablert(s):
    ln = s.line["soyler_etasjer"]
    n = s.par("soyler_reetableres")
    vol, _, cnt = columns_all(s)
    v = n * vol / cnt
    return [row("erstattes/nytt", "Søyler som settes inn igjen i 2.–5. etasje", "konstruksjonsvirke", v, "m³", ESTIMATE,
                f"{s.pkilde('soyler_reetableres')}; {stokker_ref('| ' + ln['name'] + ' |')}; {upper_table_ref()}",
                f"{n} søyler × gjennomsnittsvolumet for tømmersøylene i 1.–5. etasje i IFC ({nb(vol / cnt, 3)} m³). "
                "Kan bli ombrukt tømmer fra kjelleren.")]


def tak_tre(s):
    area, kpa = s.par("tak_areal_m2"), s.par("tak_kPa")
    rho_iso = s.density("mineralull (steinull)")
    iso_kpa = s.par("takisolasjon_m") * rho_iso * G / 1000
    v = (kpa - iso_kpa) / s.timber_kN * area
    old, _ = ifc_sum(s, {"Tak"}, zones=("kjeller", "landkar"))
    return [row("erstattes/nytt", "Ny takkonstruksjon i tre", "konstruksjonsvirke", v, "m³", ESTIMATE,
                f"{s.pkilde('tak_kPa', 'tak_areal_m2')}; {CALC}/egenvekt_ifc_resultat.json (materiale «Tak»)",
                f"Ikke prosjektert, og materialet er ikke valgt. Hele egenvekten for nytt tak ({nb(kpa)} kPa, RIB) minus "
                f"isolasjonen ({nb(iso_kpa, 2)} kPa) regnet som tre: ({nb(kpa)} − {nb(iso_kpa, 2)}) ÷ {nb(s.timber_kN)} × {area} m². "
                f"Forsiktig, fordi tekking, undertak og solceller også ligger i {nb(kpa)} kPa. Lav: like mye tre som dagens "
                f"tak i IFC ({nb(old)} m³). Høy: hele {nb(kpa)} kPa som tre.", lav=old, hoy=kpa / s.timber_kN * area)]


def takisolasjon(s):
    d, a = s.par("takisolasjon_m"), s.par("tak_areal_m2")
    v = d * a
    return [row("erstattes/nytt", "Ny isolasjon i taket, 25 cm", "mineralull (steinull)", v, "m³", MODEL,
                s.pkilde("takisolasjon_m", "tak_areal_m2"),
                f"{nb(d, 2)} m × {a} m². Produktet er ikke valgt. Faktoren er per m² ved R = 1 (39 mm, 60 kg/m³): "
                f"m³ ÷ 0,039 = {nb(v / 0.039, 0)} m² hvis densiteten er den samme; ellers skaleres etter EPD-en.")]


def gulv_1_2(s):
    a = s.par("gulv_1_2_etg_m2")
    t, lo, hi = (s.par("gulvplate_tykkelse_m", f) for f in ("verdi", "lav", "hoy"))
    return [row("erstattes/nytt", "Nye gulv i 1. og 2. etasje", "OSB", a * t, "m³", ESTIMATE,
                s.pkilde("gulv_1_2_etg_m2", "gulvplate_tykkelse_m"),
                f"{nb(a, 0)} m² BTA × {t * 1000:.0f} mm plate (lav {lo * 1000:.0f}, høy {hi * 1000:.0f} mm). Materialet er "
                "ikke valgt: OSB og tykkelsen er skjønn.", lav=a * lo, hoy=a * hi)]


# waste

FRACTION_NOTE = {
    "1142": "Levert i 2025, før tilskuddsperioden.",
    "1615": "Levert til sorteringsanlegget og deponert.",
    "9912": "Blandet avfall har ingen egen faktor i referanse.md.",
}


def avfall_levert(s):
    groups = defaultdict(list)
    with FRANZEFOSS_CSV.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            groups[(r["avfallskode"], r["fraksjon"], r["behandling"])].append(r)
    out = []
    for (code, fraction, treatment), rs in sorted(groups.items()):
        kg = sum(float(r["mengde_kg"]) for r in rs)
        receivers = sorted({r["mottak"] for r in rs if r["mottak"]}) or ["ikke oppgitt"]
        dates = sorted(r["dato"] for r in rs)
        note = (f"{len(rs)} leveranser {dates[0]}–{dates[-1]}, veid av Franzefoss. Behandling: {treatment.lower()}. "
                f"Mottak: {', '.join(receivers)}.")
        if code in FRACTION_NOTE:
            note += " " + FRACTION_NOTE[code]
        out.append(row("avfall levert", f"Levert avfall: {fraction} ({code})", "", kg, "kg", MEASURED,
                       f"{FRANZEFOSS_CSV.as_posix()} (avfallskode {code})", note))
    return out


def avfall_tak_tre(s):
    p = s.after_post("Eksisterende tak")
    t = 0.0
    for part in p["fra_for"]["deler"]:
        for z in p["fra_for"]["soner"]:
            t += s.before["tonn_per_etasje_del_sone"][p["fra_for"]["etasje"]].get(part, {}).get(z, 0.0)
    return [row("avfall gjenstående", "Eksisterende takkonstruksjon av tre (sperrer, åser og taktro)", "", t, "tonn", MODEL,
                f"{CALC}/egenvekt_for_resultat.json (Takplan); {CALC}/egenvekt_etter.json (post «{p['post']}»)",
                f"Taket rives (RIB). {nb(t * G / s.timber_kN)} m³ med {nb(s.timber_kN)} kN/m³. Sperrer og åser i 5. etasje i "
                "IFC er ikke med.")]


def avfall_fundamenter(s):
    d = load_json(f"{CALC}/soyler_maal_resultat.json")["oppsummering"]
    src = f"{CALC}/soyler_maal_resultat.json (oppsummering)"
    return [
        row("avfall gjenstående", "Søylefundamenter i betong som brytes ut, målt (akse 9–6)", "", d["volum_maalte_m3"], "m³",
            MEASURED, f"{src}; prosjektering/kjeller/mengder.md:137", "20 fundamenter, målt i desember 2026."),
        row("avfall gjenstående", "Søylefundamenter i betong som brytes ned, ikke målt", "",
            d["ikke_maalt_volum_over_bunn_grop_estimat_m3"], "m³", ESTIMATE, f"{src}; prosjektering/kjeller/mengder.md:138",
            "15 fundamenter, grovt anslag (AN79)."),
    ]


# energy

def energi(s, saving_key, name, note):
    area, ref = s.par("ek_areal_m2"), s.par("ek_ref_levert_kwh")
    kwh = ref - (s.par(saving_key) if saving_key else 0)
    return row("driftsenergi", name, "", kwh / area, "kWh/m² år", MODEL,
               s.pkilde("ek_ref_levert_kwh", "ek_areal_m2") + (f"; {s.pkilde(saving_key)}" if saving_key else ""),
               f"{nb(kwh, 0)} kWh/år ÷ {nb(area, 0)} m², netto levert energi (beregningspunkt D, NS 3031:2025, Simien). " + note)


def energi_ref(s):
    return [energi(s, None, "Levert energi etter ombyggingen uten energitiltak (energikartleggingens referansebygg)",
                   "Hele bygget i bruk, direkte elektrisk oppvarming, ikke etterisolert. Bare strøm. Rapporten oppgir "
                   "137,2 kWh/m² (linje 1131).")]


def energi_t1(s):
    return [energi(s, "ek_t1_besparelse_kwh", "Levert energi etter tiltak, tiltakspakke 1 (bygningskropp og ventilasjon)",
                   "Etterisolering, tetting, vinduer, porter og balansert ventilasjon, direkte elektrisk oppvarming. "
                   "Bare strøm. Rapporten oppgir 64,4 kWh/m² (linje 1131).")]


def energi_t3(s):
    return [energi(s, "ek_t3_besparelse_kwh", "Levert energi etter tiltak med fjernvarme, tiltakspakke 3 (valgt løsning)",
                   "Tiltakspakke 1, LED og lysstyring og fjernvarme, som er det Enova har støttet. Strøm og fjernvarme. "
                   "Tabellen er brutt i tekstuttrekket, så tallet er usikkert.")]


COMPUTED = {f.__name__: f for f in [
    areal_bygg, etasjer_3_5, areal_ref_b, areal_unngatt, areal_bta, eksisterende_tommer, eksisterende_betong, eksisterende_stal,
    densitet_lufttorr, bevart_tommer, ombruk_stolper, ombruk_andre_tommer, avfall_tommer_k, kjeller_tenner,
    kjeller_delevegger, kjeller_trappegang, xps_trappegang, kjeller_fundamenter_kanal, betongsoyler_brygga, heissjakt,
    armering_kjeller, peler, xps_kjeller, bjelkelag, gips_etasjeskillere, gips_soyler, soyler_reetablert, tak_tre,
    takisolasjon, gulv_1_2, avfall_levert, avfall_tak_tre, avfall_fundamenter, energi_ref, energi_t1, energi_t3]}
# rows that other rows depend on are computed first, in this order
PRECOMPUTE = ["kjeller_tenner", "kjeller_delevegger", "kjeller_trappegang", "betongsoyler_brygga", "heissjakt",
              "ombruk_stolper"]


# ---------------------------------------------------------------- build

def build():
    s = Sources()
    done = {k: COMPUTED[k](s) for k in PRECOMPUTE}
    rows, counter = [], defaultdict(int)
    for e in s.entries:
        if "beregnes" in e:
            key = e["beregnes"]
            new = done.pop(key, None) or COMPUTED[key](s)
        else:
            new = [{k: e.get(k, "") for k in COLUMNS if k != "id"}]
        for r in new:
            counter[e["m"]] += 1
            r["id"] = f"{e['m']}.{counter[e['m']]:02d}"
            rows.append(r)
    validate(rows, s)
    return rows


def validate(rows, s):
    errors = []
    for r in rows:
        if r["gruppe"] not in GROUPS:
            errors.append(f"{r['id']}: gruppe '{r['gruppe']}'")
        if r["status"] not in STATUSES:
            errors.append(f"{r['id']}: status '{r['status']}'")
        if r["materiale"] and r["materiale"] not in s.materials:
            errors.append(f"{r['id']}: materiale '{r['materiale']}' not in faktorer.csv")
        if not r["enhet"] or not r["kilde"]:
            errors.append(f"{r['id']}: enhet or kilde missing")
        if (r["verdi"] == "") != (r["status"] == "ikke kartlagt"):
            errors.append(f"{r['id']}: verdi must be empty exactly when status is 'ikke kartlagt'")
        if r["verdi"] != "":
            v = float(r["verdi"])
            if r["lav"] != "" and float(r["lav"]) > v + 1e-9:
                errors.append(f"{r['id']}: lav {r['lav']} above verdi {v}")
            if r["hoy"] != "" and float(r["hoy"]) < v - 1e-9:
                errors.append(f"{r['id']}: hoy {r['hoy']} below verdi {v}")
    if errors:
        sys.exit("validation failed:\n" + "\n".join(errors))


def to_csv(rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({k: num(r[k]) if k in ("verdi", "lav", "hoy") else r[k] for k in COLUMNS})
    return buf.getvalue()


def summary(rows):
    by_status = defaultdict(int)
    for r in rows:
        by_status[r["status"]] += 1
    print(f"{len(rows)} rows: " + ", ".join(f"{k} {v}" for k, v in sorted(by_status.items())))
    concrete = sum(float(r["verdi"]) for r in rows if r["materiale"].startswith("betong") and r["gruppe"] == "erstattes/nytt")
    print(f"new concrete: {concrete:.1f} m3")


def stamp_block():
    """Line for mengder.md: the newest change in the cellar basis the table was made from."""
    import datetime
    newest = max(CELLAR_SOURCES, key=lambda f: Path(f).stat().st_mtime)
    when = datetime.datetime.fromtimestamp(Path(newest).stat().st_mtime).strftime("%Y-%m-%d %H:%M")
    return (f"Kjellergrunnlaget slik det sto {when} (sist endrede kildefil: `{newest}`). "
            f"Kildefilene fra grunnlaget er listet i `CELLAR_SOURCES` i scriptet.")


def md_with_stamp(text, block):
    start, end = "<!-- BEGIN:grunnlag -->", "<!-- END:grunnlag -->"
    a, b = text.index(start) + len(start), text.index(end)
    return text[:a] + "\n" + block + "\n" + text[b:]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="print ok if mengder.csv matches what the script makes")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    text = to_csv(build())
    md = OUT_MD.read_text(encoding="utf-8")
    new_md = md_with_stamp(md, stamp_block())
    if args.check:
        current = OUT_CSV.read_text(encoding="utf-8") if OUT_CSV.exists() else ""
        if current != text:
            sys.exit(f"{OUT_CSV} is out of date; run uv run scripts/ombruk_mengder.py")
        if md != new_md:
            sys.exit(f"the cellar basis has changed since {OUT_MD} was made (the quantities are the same); "
                     "check the markdown-based rows listed there and run uv run scripts/ombruk_mengder.py")
        print("ok")
        return
    OUT_CSV.write_text(text, encoding="utf-8")
    OUT_MD.write_text(new_md, encoding="utf-8")
    print(f"{OUT_CSV}: written")
    summary(list(csv.DictReader(io.StringIO(text))))


if __name__ == "__main__":
    main()
