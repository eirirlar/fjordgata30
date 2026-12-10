# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "beautifulsoup4",
#     "lxml",
# ]
# ///
"""
Download whole chapters (or selected sections) of Norwegian laws and
regulations from lovdata.no with curl, and save them verbatim as Markdown
in bakgrunn/lovverk/.

Lists ("a.", "b.") and footnotes are kept as structure. After writing, every
section is checked: the characters in the Markdown must equal the characters
in the Lovdata HTML for that section (whitespace and the Markdown structure
the script adds are ignored).

Run from the project root:
    uv run scripts/download_lovkapittel.py            # all jobs
    uv run scripts/download_lovkapittel.py --list     # show jobs
    uv run scripts/download_lovkapittel.py --only pbl_kap23_ansvar_i_byggesaker.md

Jobs are defined in JOBS below. A regulation is fetched once as a whole
document; a law whose whole-document page has no section text (pbl) is
fetched one section page at a time.
"""
import argparse
import datetime
import re
import subprocess
import sys
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag

OUT_DIR = Path("bakgrunn/lovverk")
USER_AGENT = "Mozilla/5.0"

SOURCES = {
    "sak10": {
        "title": "Forskrift om byggesak (byggesaksforskriften) av 26. mars 2010 nr. 488",
        "short": "SAK10",
        "doc_url": "https://lovdata.no/dokument/SF/forskrift/2010-03-26-488",
        "section_url": "https://lovdata.no/forskrift/2010-03-26-488/§{n}",
        "per_section": False,
    },
    "pbl": {
        "title": "Lov om planlegging og byggesaksbehandling (plan- og bygningsloven) av 27. juni 2008 nr. 71",
        "short": "pbl",
        "doc_url": "https://lovdata.no/dokument/NL/lov/2008-06-27-71",
        "section_url": "https://lovdata.no/dokument/NL/lov/2008-06-27-71/%C2%A7{n}",
        "per_section": True,
    },
}

JOBS = [
    {
        "file": "byggesaksforskriften_1-2_definisjoner.md",
        "source": "sak10",
        "heading": "Byggesaksforskriften (SAK10) § 1-2 – Definisjoner",
        "sections": ["1-2"],
    },
    {
        "file": "byggesaksforskriften_5-3_gjennomforingsplan.md",
        "source": "sak10",
        "heading": "Byggesaksforskriften (SAK10) § 5-3 – Gjennomføringsplan",
        "sections": ["5-3"],
    },
    {
        "file": "byggesaksforskriften_5-1_5-4_5-5_6-4_soknad_og_rammetillatelse.md",
        "source": "sak10",
        "heading": "Byggesaksforskriften (SAK10) §§ 5-1, 5-4, 5-5 og 6-4 – søknad, dokumentasjon og rammetillatelse",
        "sections": ["5-1", "5-4", "5-5", "6-4"],
    },
    {
        "file": "byggesaksforskriften_kap09_foretak_og_tiltaksklasser.md",
        "source": "sak10",
        "heading": "Byggesaksforskriften (SAK10) kapittel 9 – Foretak og tiltaksklasser",
        "sections": ["9-1", "9-2", "9-3", "9-4"],
    },
    {
        "file": "byggesaksforskriften_kap11_utdanning_og_praksis.md",
        "source": "sak10",
        "heading": "Byggesaksforskriften (SAK10) kapittel 11 – Krav til utdanning og praksis",
        "sections": ["11-1", "11-2", "11-3", "11-4", "11-5"],
    },
    {
        "file": "byggesaksforskriften_kap12_ansvar.md",
        "source": "sak10",
        "heading": "Byggesaksforskriften (SAK10) kapittel 12 – Ansvar",
        "sections": ["12-1", "12-2", "12-3", "12-4", "12-5", "12-6"],
    },
    {
        "file": "byggesaksforskriften_13-5_godkjenningsomrader.md",
        "source": "sak10",
        "heading": "Byggesaksforskriften (SAK10) § 13-5 – Godkjenningsområder for sentral godkjenning av foretak",
        "sections": ["13-5"],
    },
    {
        "file": "byggesaksforskriften_kap14_kontroll_av_tiltak.md",
        "source": "sak10",
        "heading": "Byggesaksforskriften (SAK10) kapittel 14 – Kontroll av tiltak",
        "sections": ["14-1", "14-2", "14-3", "14-4", "14-5", "14-6", "14-7", "14-8"],
    },
    {
        "file": "pbl_kap21_soknad_og_saksbehandling.md",
        "source": "pbl",
        "heading": "Plan- og bygningsloven kapittel 21 – Krav til innhold og behandling av søknader",
        "sections": ["21-1", "21-2", "21-3", "21-4", "21-5", "21-6", "21-7", "21-8", "21-9", "21-10"],
    },
    {
        "file": "pbl_kap22_sentral_godkjenning.md",
        "source": "pbl",
        "heading": "Plan- og bygningsloven kapittel 22 – Sentral godkjenning av foretak",
        "sections": ["22-1", "22-2", "22-3", "22-4", "22-5"],
    },
    {
        "file": "pbl_kap23_ansvar_i_byggesaker.md",
        "source": "pbl",
        "heading": "Plan- og bygningsloven kapittel 23 – Ansvar i byggesaker",
        "sections": ["23-1", "23-2", "23-3", "23-3b", "23-4", "23-5", "23-6", "23-7", "23-8", "23-9"],
    },
    {
        "file": "pbl_kap24_kvalitetssikring_og_kontroll.md",
        "source": "pbl",
        "heading": "Plan- og bygningsloven kapittel 24 – Kvalitetssikring og kontroll med prosjektering og utførelse av tiltak",
        "sections": ["24-1", "24-2"],
    },
]


def fetch(url: str) -> str:
    result = subprocess.run(
        ["curl", "-s", "-L", "--fail", "-A", USER_AGENT, url],
        capture_output=True,
        check=True,
    )
    return result.stdout.decode("utf-8")


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def render_table(table: Tag) -> list[str]:
    """Render a Lovdata data table as a Markdown pipe table. Line breaks in a cell become <br>."""
    table = BeautifulSoup(str(table), "lxml").find("table")  # copy: <br> is replaced below
    rows: list[list[str]] = []
    for tr in table.find_all("tr"):
        cells = []
        for cell in tr.find_all(["th", "td"], recursive=False):
            if cell.get("rowspan") or cell.get("colspan"):
                raise ValueError("table with merged cells is not supported")
            for br in cell.find_all("br"):
                br.replace_with(" <br> ")
            cells.append(clean(cell.get_text("")).replace(" <br> ", "<br>"))
        rows.append(cells)
    width = max(len(r) for r in rows)
    if any(len(r) != width for r in rows):
        raise ValueError("table rows have different lengths")
    out = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * width]
    out += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return out


def render_section(sec: Tag) -> tuple[str, str, list[str]]:
    """Return (label, title, markdown lines) for one PARAGRAF_ element."""
    label = clean(sec.find(class_="paragrafValue").get_text(""))
    title_el = sec.find(class_="paragrafTittel")
    title = clean(title_el.get_text("")) if title_el else ""
    lines: list[str] = []
    footnotes: list[str] = []

    def walk(node: Tag) -> None:
        for child in node.children:
            if isinstance(child, NavigableString) or not isinstance(child, Tag):
                continue
            classes = child.get("class", [])
            if child.name == "h4" or "share-paragraf" in classes:
                continue
            if child.name == "p":
                lines.append(clean(child.get_text("")))
                lines.append("")
            elif child.name == "table" and "listeItem" in classes:
                level = int(child.get("data-level", "1"))
                cells = child.find("tr").find_all("td", recursive=False)
                marker = clean(cells[0].get_text(""))
                text = clean(cells[1].get_text("")) if len(cells) > 1 else ""
                indent = "    " * (level - 1)
                lines.append(f"{indent}- {marker} {text}".rstrip())
                lines.append("")
            elif child.name == "table" and "lovdataDocumentTable" in classes:
                lines.extend(render_table(child))
                lines.append("")
            elif child.name == "table" and "fotnote" in classes:
                for tr in child.find_all("tr"):
                    tds = tr.find_all("td", recursive=False)
                    footnotes.append(clean(" ".join(td.get_text("") for td in tds)))
            else:
                walk(child)

    walk(sec)
    if footnotes:
        lines.append("Fotnoter:")
        lines.append("")
        for fn in footnotes:
            lines.append(f"- {fn}")
        lines.append("")
    return label, title, lines


def rendered_chars(lines: list[str]) -> str:
    """The rendered text with the Markdown structure this script adds removed, and no whitespace."""
    kept = []
    for line in lines:
        if line == "Fotnoter:" or re.fullmatch(r"\|(---\|)+", line):
            continue
        line = re.sub(r"^\s*- ", "", line)
        if line.startswith("|"):
            line = line.replace("|", "")
        kept.append(line.replace("<br>", ""))
    return re.sub(r"\s+", "", "".join(kept))


def source_chars(sec: Tag) -> str:
    """The section's text in the Lovdata HTML, without the share link, and no whitespace."""
    sec = BeautifulSoup(str(sec), "lxml")
    for el in sec.select(".share-paragraf"):
        el.decompose()
    return re.sub(r"\s+", "", sec.get_text(""))


def find_section(html: str, n: str) -> Tag:
    soup = BeautifulSoup(html, "lxml")
    sec = soup.find(id=f"PARAGRAF_{n}")
    if sec is None:
        raise ValueError(f"PARAGRAF_{n} not found")
    return sec


def run_job(job: dict, cache: dict, today: str) -> bool:
    src = SOURCES[job["source"]]
    out: list[str] = [
        f"# {job['heading']}",
        "",
        f"**{'Forskrift' if job['source'] == 'sak10' else 'Lov'}:** {src['title']}\\",
        f"**Kilde:** <{src['doc_url']}>\\",
        f"**Hentet:** {today} (curl + Python-parsing, `scripts/download_lovkapittel.py`)\\",
        f"**Paragrafer:** {', '.join('§ ' + s for s in job['sections'])}",
        "",
        "Teksten er ordrett fra Lovdata. Bokstavpunkter er satt som Markdown-lister, og fotnoter står under paragrafen de hører til.",
        "",
        "---",
        "",
    ]
    ok = True
    for n in job["sections"]:
        if src["per_section"]:
            url = src["section_url"].format(n=n)
            if url not in cache:
                cache[url] = fetch(url)
            html = cache[url]
        else:
            if src["doc_url"] not in cache:
                cache[src["doc_url"]] = fetch(src["doc_url"])
            html = cache[src["doc_url"]]
        sec = find_section(html, n)
        label, title, lines = render_section(sec)
        block = [f"## {label} {title}".rstrip(), "", f"Kilde: <{src['section_url'].format(n=n)}>", ""] + lines
        rendered = rendered_chars([label, title] + lines)
        expected = source_chars(sec)
        if rendered != expected:
            ok = False
            i = next((k for k, (x, y) in enumerate(zip(rendered, expected)) if x != y), min(len(rendered), len(expected)))
            print(f"  MISMATCH {job['file']} § {n} at char {i}: ...{rendered[i-20:i+20]!r} vs ...{expected[i-20:i+20]!r}")
        out.extend(block)
    path = OUT_DIR / job["file"]
    path.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    print(f"{'ok' if ok else 'CHECK'}  {path}")
    return ok


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--list", action="store_true", help="list jobs and exit")
    parser.add_argument("--only", help="run only the job with this output file name")
    args = parser.parse_args()
    if args.list:
        for job in JOBS:
            print(f"{job['file']}: {job['source']} § {', '.join(job['sections'])}")
        return 0
    today = datetime.date.today().isoformat()
    cache: dict = {}
    jobs = [j for j in JOBS if not args.only or j["file"] == args.only]
    results = [run_job(j, cache, today) for j in jobs]
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
