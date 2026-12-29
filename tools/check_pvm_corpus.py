#!/usr/bin/env python3
"""Validate the Proto-Viet-Muong source corpus in data/pvm/.

Structure checks (always run):
  * sources.json / lexicon.json / rules.json / conflicts.json parse and have the required fields
  * every entry names a registered source, a valid support level and an exact locator
  * ids are unique; conflict ids referenced by entries exist

Verbatim checks (only with --texts DIR):
  DIR holds one UTF-8 file per source id, named <ID>.txt, produced by `pdftotext -layout`
  (see data/pvm/README.md). Every `quote` is searched in the text of its source,
  ignoring whitespace and typographic quote variants; every lexicon `form` must occur in
  its own quote or in the text. Anything that fails is listed and the exit status is 1.

Usage:
  python3 tools/check_pvm_corpus.py                 # structure only
  python3 tools/check_pvm_corpus.py --texts DIR     # structure + verbatim quotes
"""
import argparse
import csv
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "pvm"

SUPPORT = {"primary-stated", "primary-provisional", "secondary-cited"}
ACCESS = {"full-text", "full-text-partial", "snippet-only", "not-accessed"}
TABLE_COLUMNS = ["row_id", "section_line", "extra_senses", "pong_c", "viet", "pong", "phong",
                 "toum", "liha", "ferlus_no", "sens_fr", "pdf_page"]


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def squash(s):
    """Whitespace-free NFC form with typographic quotes folded, for substring tests."""
    s = unicodedata.normalize("NFC", s)
    for a, b in (("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\u00a0", " ")):
        s = s.replace(a, b)
    return re.sub(r"\s+", "", s)


def check_structure(errors):
    sources = load("sources.json")["sources"]
    source_ids = {s["id"] for s in sources}
    if len(source_ids) != len(sources):
        errors.append("duplicate source ids")
    for s in sources:
        for key in ("id", "author", "year", "title", "venue", "pages", "access_date", "access_level"):
            if key not in s or s[key] in ("", None):
                errors.append(f"source {s.get('id')}: missing {key}")
        if s.get("access_level") not in ACCESS:
            errors.append(f"source {s.get('id')}: bad access_level {s.get('access_level')!r}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(s.get("access_date", ""))):
            errors.append(f"source {s.get('id')}: access_date is not YYYY-MM-DD")
        if s.get("access_level") in ("full-text", "full-text-partial") and not (s.get("url") or s.get("pdf_url")):
            errors.append(f"source {s.get('id')}: read but no URL")

    conflicts = load("conflicts.json")["conflicts"]
    conflict_ids = {c["id"] for c in conflicts}
    if len(conflict_ids) != len(conflicts):
        errors.append("duplicate conflict ids")
    for c in conflicts:
        if not c.get("positions") or len(c["positions"]) < 2:
            errors.append(f"conflict {c['id']}: needs at least two positions")
        for p in c.get("positions", []):
            for key in ("holder", "source", "locator", "position", "quote"):
                if not p.get(key):
                    errors.append(f"conflict {c['id']}: position missing {key}")
            if p.get("source") not in source_ids:
                errors.append(f"conflict {c['id']}: unknown source {p.get('source')!r}")
        if not c.get("status"):
            errors.append(f"conflict {c['id']}: missing status")

    seen = set()
    lex = load("lexicon.json")["entries"]
    for e in lex:
        where = f"lexicon {e.get('id')}"
        if e["id"] in seen:
            errors.append(f"{where}: duplicate id")
        seen.add(e["id"])
        for key in ("source", "locator", "stage_label", "form", "support", "quote"):
            if not e.get(key):
                errors.append(f"{where}: missing {key}")
        if e.get("source") not in source_ids:
            errors.append(f"{where}: unknown source {e.get('source')!r}")
        if e.get("support") not in SUPPORT:
            errors.append(f"{where}: bad support {e.get('support')!r}")
        for cid in e.get("conflicts", []):
            if cid not in conflict_ids:
                errors.append(f"{where}: unknown conflict {cid}")

    rules = load("rules.json")["rules"]
    for r in rules:
        where = f"rule {r.get('id')}"
        if r["id"] in seen:
            errors.append(f"{where}: duplicate id")
        seen.add(r["id"])
        for key in ("category", "statement", "support", "evidence"):
            if not r.get(key):
                errors.append(f"{where}: missing {key}")
        if r.get("support") not in SUPPORT:
            errors.append(f"{where}: bad support {r.get('support')!r}")
        for cid in r.get("conflicts", []):
            if cid not in conflict_ids:
                errors.append(f"{where}: unknown conflict {cid}")
        for ev in r.get("evidence", []):
            for key in ("source", "locator", "quote"):
                if not ev.get(key):
                    errors.append(f"{where}: evidence missing {key}")
            if ev.get("source") not in source_ids:
                errors.append(f"{where}: unknown source {ev.get('source')!r}")
    return sources, lex, rules, conflicts


def check_table(errors):
    path = DATA / "ferlus2014_pong_table.tsv"
    if not path.exists():
        errors.append("ferlus2014_pong_table.tsv missing")
        return
    with path.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    if not rows:
        errors.append("ferlus2014_pong_table.tsv is empty")
        return
    if list(rows[0].keys()) != TABLE_COLUMNS:
        errors.append(f"ferlus2014_pong_table.tsv columns are {list(rows[0].keys())}")
    ids = [r["row_id"] for r in rows]
    if len(set(ids)) != len(ids):
        errors.append("ferlus2014_pong_table.tsv: duplicate row ids")


def check_texts(texts_dir, sources, lex, rules, conflicts, errors):
    squashed = {}
    for s in sources:
        f = Path(texts_dir) / f"{s['id']}.txt"
        if f.exists():
            squashed[s["id"]] = squash(f.read_text(encoding="utf-8"))
    checked = 0

    def need(source_id, quote, where):
        nonlocal checked
        if source_id not in squashed:
            errors.append(f"{where}: no text file for source {source_id}")
            return
        checked += 1
        if squash(quote) not in squashed[source_id]:
            errors.append(f"{where}: quote not found in {source_id}: {quote[:80]!r}")

    for e in lex:
        where = f"lexicon {e['id']}"
        need(e["source"], e["quote"], where)
        if squash(e["form"].replace("(?)", "")) not in squash(e["quote"]) and e["source"] in squashed:
            if squash(e["form"]) not in squashed[e["source"]]:
                errors.append(f"{where}: form {e['form']!r} not in quote or source text")
        if e.get("viet") and e["source"] in squashed:
            first = re.split(r"[ ,;(]", e["viet"])[0]
            if first and squash(first) not in squashed[e["source"]]:
                errors.append(f"{where}: viet reflex {e['viet']!r} not in source text")
    for r in rules:
        for ev in r["evidence"]:
            need(ev["source"], ev["quote"], f"rule {r['id']}")
        for item in r.get("content", []):
            if isinstance(item, dict) and item.get("quote"):
                need(r["evidence"][0]["source"], item["quote"], f"rule {r['id']} content")
    for c in conflicts:
        for p in c["positions"]:
            if p["source"] in squashed:
                need(p["source"], p["quote"], f"conflict {c['id']}")
    return checked


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--texts", help="directory of <SOURCEID>.txt files for verbatim checks")
    args = ap.parse_args(argv)
    errors = []
    sources, lex, rules, conflicts = check_structure(errors)
    check_table(errors)
    checked = 0
    if args.texts:
        checked = check_texts(args.texts, sources, lex, rules, conflicts, errors)
    print(f"{len(sources)} sources, {len(lex)} lexical entries, {len(rules)} rules, "
          f"{len(conflicts)} conflicts; {checked} quotes checked verbatim")
    for err in errors:
        print("ERROR:", err)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
