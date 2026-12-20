# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Summarise token usage from Claude Code session logs.

Reads only model, time, effort and token counts from the logs in ~/.claude/projects
(all projects), and weights them with API prices. The logs lie outside the project
folder, so running this needs the user's permission (see CLAUDE.md, Tillatelser).

Usage (from the project root):
    uv run scripts/token_usage.py                  # last 24 hours, all projects
    uv run scripts/token_usage.py --hours 72
    uv run scripts/token_usage.py --session cc108998   # what filled one conversation

Background and the first measurement: docs/tokenforbruk.md
"""
import argparse
import glob
import json
import os
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

# USD per million tokens: input, cache write 5 min, cache write 1 h, cache read, output.
# Source: the price table in docs/arbeidsregler/agenter.md (fetched 2026-12-17).
PRICES = {
    "fable": (8, 10, 16, 0.20, 40),
    "mythos": (8, 10, 16, 0.20, 40),
    "opus": (4, 5, 8, 0.20, 20),
    "sonnet": (2, 2.5, 4, 0.10, 10),
}
CHARS_PER_TOKEN = 2.7  # calibrated on the startup context: 152 k chars = 57 k tokens


def family(model):
    return next((k for k in PRICES if k in (model or "")), None)


def parse_time(text):
    try:
        return datetime.fromisoformat(text.replace("Z", "+00:00"))
    except (AttributeError, ValueError):
        return None


def agent_role(path):
    meta = path[: -len(".jsonl")] + ".meta.json"
    try:
        with open(meta, encoding="utf-8") as fh:
            return "agent:" + str(json.load(fh).get("agentType"))
    except (OSError, ValueError):
        return "agent:?"


def load_calls(root, since):
    """One record per API call, deduplicated on message id across files."""
    calls = {}
    for path in glob.glob(os.path.join(root, "**", "*.jsonl"), recursive=True):
        if os.path.getmtime(path) < since.timestamp() - 3600:
            continue
        parts = Path(path).relative_to(root).parts
        is_agent = "subagents" in parts
        role = agent_role(path) if is_agent else "hovedsesjon"
        session = parts[1] if is_agent else parts[1].removesuffix(".jsonl")
        effort = None
        with open(path, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                if isinstance(row.get("effort"), str):
                    effort = row["effort"]
                if row.get("type") != "assistant":
                    continue
                msg = row.get("message") or {}
                usage = msg.get("usage")
                ts = parse_time(row.get("timestamp"))
                if not isinstance(usage, dict) or ts is None or not msg.get("id"):
                    continue
                created = usage.get("cache_creation") or {}
                w1h = created.get("ephemeral_1h_input_tokens") or 0
                w5m = created.get("ephemeral_5m_input_tokens") or 0
                if not created:
                    w5m = usage.get("cache_creation_input_tokens") or 0
                rec = {
                    "project": parts[0], "session": session, "role": role, "thread": path,
                    "model": msg.get("model"), "ts": ts, "effort": effort,
                    "inp": usage.get("input_tokens") or 0, "w5m": w5m, "w1h": w1h,
                    "read": usage.get("cache_read_input_tokens") or 0,
                    "out": usage.get("output_tokens") or 0,
                    "think": (usage.get("output_tokens_details") or {}).get("thinking_tokens") or 0,
                }
                old = calls.get(msg["id"])
                if old is None or rec["out"] >= old["out"]:
                    if old is not None:
                        rec["ts"] = min(old["ts"], ts)
                    calls[msg["id"]] = rec
    rows = [r for r in calls.values() if r["ts"] >= since and r["model"] and r["model"] != "<synthetic>"]
    for r in rows:
        price = PRICES.get(family(r["model"]), (0, 0, 0, 0, 0))
        r["parts"] = tuple(n * p / 1e6 for n, p in zip((r["inp"], r["w5m"], r["w1h"], r["read"], r["out"]), price))
        r["cost"] = sum(r["parts"])
        r["ctx"] = r["inp"] + r["w5m"] + r["w1h"] + r["read"]
    return rows


def table(rows, total, title, key, top=None):
    agg = defaultdict(lambda: defaultdict(float))
    for r in rows:
        a = agg[key(r)]
        a["calls"] += 1
        for f in ("cost", "out", "think", "read"):
            a[f] += r[f]
        a["write"] += r["w5m"] + r["w1h"]
    print(f"\n## {title}")
    print(f"{'':40} {'andel':>6} {'USD':>8} {'kall':>6} {'svar k':>8} {'tenk k':>8} {'lest M':>8} {'skrevet k':>10}")
    for k, a in sorted(agg.items(), key=lambda kv: -kv[1]["cost"])[:top]:
        print(f"{str(k)[:40]:40} {100 * a['cost'] / total:5.1f}% {a['cost']:8.2f} {int(a['calls']):6d} "
              f"{a['out'] / 1e3:8.0f} {a['think'] / 1e3:8.0f} {a['read'] / 1e6:8.1f} {a['write'] / 1e3:10.0f}")


def report(rows, since, now):
    total = sum(r["cost"] for r in rows) or 1e-9
    short = lambda p: p.replace("C--dev-src-", "")
    print(f"Periode: {since.astimezone():%Y-%m-%d %H:%M} til {now.astimezone():%Y-%m-%d %H:%M}. "
          f"Kall: {len(rows)}. Sum etter API-priser: {total:.2f} USD")
    unpriced = sorted({r["model"] for r in rows if not family(r["model"])})
    if unpriced:
        print("Modeller uten pris (ikke med i USD):", ", ".join(unpriced))
    table(rows, total, "Per prosjekt", lambda r: short(r["project"]))
    table(rows, total, "Hovedsesjon og agenttyper", lambda r: f"{r['role']} ({family(r['model'])}, {r['effort']})")

    print("\n## Kostnad per type tokens")
    names = ("vanlig inndata", "skrive til lager, 5 min", "skrive til lager, 1 time", "lese fra lager", "svar, inkl. tenking")
    for i, name in enumerate(names):
        c = sum(r["parts"][i] for r in rows)
        print(f"{name:26} {100 * c / total:5.1f}%  {c:8.2f} USD")
    think = sum(r["parts"][4] * r["think"] / r["out"] for r in rows if r["out"])
    print(f"{'  herav tenking':26} {100 * think / total:5.1f}%")

    print("\n## Hele samtalen skrevet til lageret på nytt (hovedsesjoner)")
    threads = defaultdict(list)
    for r in rows:
        if r["role"] == "hovedsesjon":
            threads[r["thread"]].append(r)
    count = cost = 0
    for calls in threads.values():
        calls.sort(key=lambda r: r["ts"])
        for prev, cur in zip(calls, calls[1:]):
            written = cur["w5m"] + cur["w1h"]
            if cur["ctx"] > 30000 and written > 0.5 * cur["ctx"]:
                gap = (cur["ts"] - prev["ts"]).total_seconds() / 60
                usd = cur["parts"][1] + cur["parts"][2]
                count += 1
                cost += usd
                print(f"  {short(cur['project']):14} {cur['ts'].astimezone():%d. %H:%M}  pause {gap:5.0f} min  "
                      f"skrevet {written / 1e3:5.0f} k av {cur['ctx'] / 1e3:5.0f} k  {usd:6.2f} USD")
    print(f"  i alt {count} ganger, {cost:.2f} USD, {100 * cost / total:.1f}% (første kall i perioden for hver samtale er ikke med)")

    print("\n## Samtalene (hovedsesjon med egne agenter)")
    sessions = defaultdict(lambda: defaultdict(float))
    for r in rows:
        s = sessions[(short(r["project"]), r["session"][:8])]
        s["cost"] += r["cost"]
        if r["role"] == "hovedsesjon":
            s["main"] += r["cost"]
            s["calls"] += 1
            s["max"] = max(s["max"], r["ctx"])
            s["min"] = min(s["min"] or 1e12, r["ctx"])
    print(f"{'prosjekt':14} {'id':8} {'andel':>6} {'USD':>7} {'hoved':>7} {'kall':>5} {'kontekst min-maks k':>20}")
    for (proj, sid), s in sorted(sessions.items(), key=lambda kv: -kv[1]["cost"])[:15]:
        print(f"{proj:14} {sid:8} {100 * s['cost'] / total:5.1f}% {s['cost']:7.2f} {s['main']:7.2f} "
              f"{int(s['calls']):5d} {s['min'] / 1e3:9.0f} - {s['max'] / 1e3:<8.0f}")


def text_size(content):
    if isinstance(content, str):
        return len(content)
    if not isinstance(content, list):
        return 0
    size = 0
    for block in content:
        if isinstance(block, dict):
            size += len(block.get("text") or "") if block.get("type") == "text" else text_size(block.get("content"))
    return size


def session_growth(root, session_id):
    """Sizes of what was added to one main conversation, by category. No content is printed."""
    matches = glob.glob(os.path.join(root, "*", session_id + "*.jsonl"))
    if not matches:
        sys.exit(f"No session log starts with {session_id}")
    grow, count, tool_names, contexts = defaultdict(float), defaultdict(int), {}, []
    with open(matches[0], encoding="utf-8", errors="replace") as fh:
        for line in fh:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            msg = row.get("message") or {}
            content = msg.get("content")
            blocks = content if isinstance(content, list) else []
            if row.get("type") == "assistant":
                usage = msg.get("usage") or {}
                ctx = sum(usage.get(k) or 0 for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
                if ctx:
                    contexts.append(ctx)
                for b in blocks:
                    if b.get("type") == "tool_use":
                        tool_names[b["id"]] = b.get("name")
                        key = "modellen: kall til " + str(b.get("name"))
                        grow[key] += len(json.dumps(b.get("input") or {}, ensure_ascii=False))
                        count[key] += 1
                    elif b.get("type") == "text":
                        grow["modellen: tekst til brukeren"] += len(b.get("text") or "")
                        count["modellen: tekst til brukeren"] += 1
            elif row.get("type") == "user":
                if isinstance(content, str):
                    grow["brukeren: tekst"] += len(content)
                    count["brukeren: tekst"] += 1
                for b in blocks:
                    if b.get("type") == "tool_result":
                        key = "resultat: " + str(tool_names.get(b.get("tool_use_id"), "?"))
                        grow[key] += text_size(b.get("content"))
                        count[key] += 1
                    elif b.get("type") == "text":
                        grow["brukeren: tekst"] += len(b.get("text") or "")
                        count["brukeren: tekst"] += 1
    if contexts:
        print(f"Samtale {session_id}: kontekst {contexts[0] / 1e3:.0f} k -> maks {max(contexts) / 1e3:.0f} k tokens, {len(contexts)} kall")
    print(f"{'':44} {'antall':>6} {'k tegn':>8} {'ca. k tokens':>13}")
    for key, size in sorted(grow.items(), key=lambda kv: -kv[1])[:20]:
        print(f"{key[:44]:44} {count[key]:6d} {size / 1e3:8.0f} {size / CHARS_PER_TOKEN / 1e3:13.0f}")
    print("Tenking og vedlegg fra Claude Code er ikke med. Tokens er omregnet fra tegn.")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", default=str(Path.home() / ".claude" / "projects"), help="folder with session logs")
    parser.add_argument("--hours", type=float, default=24, help="how far back to look")
    parser.add_argument("--session", help="first characters of a session id: show what filled that conversation")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    if args.session:
        session_growth(args.root, args.session)
        return
    now = datetime.now(timezone.utc)
    since = now - timedelta(hours=args.hours)
    report(load_calls(args.root, since), since, now)


if __name__ == "__main__":
    main()
