"""Tests for the Proto-Viet-Muong source corpus in data/pvm/ (structure, not linguistics)."""
import csv
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_pvm_corpus  # noqa: E402
import extract_ferlus2014_table as extractor  # noqa: E402

DATA = ROOT / "data" / "pvm"


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


class CorpusStructureTests(unittest.TestCase):
    def test_structure_is_valid(self):
        self.assertEqual(check_pvm_corpus.main([]), 0)

    def test_every_lexical_entry_has_locator_and_quote(self):
        entries = load("lexicon.json")["entries"]
        self.assertGreater(len(entries), 40)
        for e in entries:
            self.assertTrue(e["locator"].strip(), e["id"])
            self.assertTrue(e["quote"].strip(), e["id"])

    def test_unread_sources_back_no_lexical_entry_or_rule(self):
        sources = {s["id"]: s for s in load("sources.json")["sources"]}
        unread = {k for k, v in sources.items() if v["access_level"] in ("snippet-only", "not-accessed")}
        self.assertFalse([e["id"] for e in load("lexicon.json")["entries"] if e["source"] in unread])
        for r in load("rules.json")["rules"]:
            self.assertFalse([ev["source"] for ev in r["evidence"] if ev["source"] in unread], r["id"])

    def test_conflicts_cover_the_known_disputes(self):
        ids = {c["id"] for c in load("conflicts.json")["conflicts"]}
        for needed in ("CF-IMPLOSIVE-BILABIAL", "CF-TONOGENESIS-MECHANISM", "CF-NORTH-SOUTH-VOICING", "CF-TERMINOLOGY"):
            self.assertIn(needed, ids)

    def test_pong_table_rows_are_complete(self):
        with (DATA / "ferlus2014_pong_table.tsv").open(encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh, delimiter="\t"))
        self.assertGreater(len(rows), 800)
        for r in rows:
            self.assertTrue(r["pong_c"] and r["ferlus_no"] and r["sens_fr"], r["row_id"])


class ExtractorTests(unittest.TestCase):
    SAMPLE = (
        "Pong C   Viet      Pong     Phong    Toum     Liha     N°      sens\n"
        "\n"
        "   iː    ay/ây/i   iː       iː       ei       ʌj (=əi)\n"
        "\n"
        "kʰriː¹   si        kʰliː    kʰliː    kʰlei    kʰləi    82.31   banian\n"
        ">piː³    o         piː      piː      pei      pəi      462.2   pipeau\n"
        "                                                       397.16\n"
        "garbled line with one cell\n"
    )

    def test_rows_are_copied_verbatim(self):
        rows, _ = extractor.parse(self.SAMPLE)
        self.assertEqual([r["pong_c"] for r in rows], ["kʰriː¹", ">piː³"])
        self.assertEqual(rows[0]["sens_fr"], "banian")
        self.assertEqual(rows[1]["viet"], "o")
        self.assertEqual(rows[0]["section_line"], "iː ay/ây/i iː iː ei ʌj (=əi)")

    def test_unparseable_lines_are_reported_not_guessed(self):
        rows, skipped = extractor.parse(self.SAMPLE)
        self.assertEqual(len(rows), 2)
        self.assertEqual([line.strip() for _, line in skipped], ["garbled line with one cell"])


if __name__ == "__main__":
    unittest.main()
