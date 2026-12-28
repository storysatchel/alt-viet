"""Tests for the Proto-Viet-Muong stage: lexicon rows, executable rules, page, traceability.

These test structure and fidelity to the sources, not linguistics: that every form is the printed
one, that every row and rule cites a source that was read, and that nothing outside the stage moved.
"""
import csv
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import build_data  # noqa: E402
import pvm_stage  # noqa: E402
from helpers import SRC, au_run, lexicon_ids, translate  # noqa: E402

PAGE = (SRC / "pvm.md.au").read_text(encoding="utf-8")
YAML = (SRC / "morphology.yaml").read_text(encoding="utf-8")


def lexicon_rows():
    with open(SRC / "lexicon.csv", encoding="utf-8", newline="") as f:
        return {row["id"]: row for row in csv.DictReader(f)}


class PvmLexiconTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pvm = pvm_stage.Pvm()
        cls.rows = lexicon_rows()
        cls.entries = cls.pvm.stage_entries()
        cls.ids = [pvm_stage.lexicon_id(e) for e in cls.entries]

    def test_one_row_per_entry_and_only_proto_austroasiatic_is_left_out(self):
        self.assertEqual(sorted(i for i in self.rows if i.startswith("pvm_")), sorted(self.ids))
        self.assertEqual(len(self.entries) + len(self.pvm.left_out()), len(self.pvm.entries))
        self.assertEqual(sorted(e["stage_label"] for e in self.pvm.left_out()), ["proto-Austroasiatic"] * 2)

    def test_the_cell_is_the_printed_form_byte_for_byte(self):
        for e, i in zip(self.entries, self.ids):
            self.assertEqual(self.rows[i]["pvm"], e["form"], i)

    def test_audition_returns_the_printed_form_unchanged(self):
        self.assertEqual(translate("pvm", self.ids), [e["form"] for e in self.entries])

    def test_uncertainty_and_notation_marks_survive(self):
        out = dict(zip(self.ids, translate("pvm", self.ids)))
        self.assertEqual(out["pvm_shi2015_06"], "*-ŋamʔ (?)")
        self.assertEqual(out["pvm_fer1982_02"], "*/saŋ ∽ saaŋ/")
        self.assertEqual(out["pvm_fer1999_t3_02n"], "*cin/cən")
        self.assertEqual(out["pvm_fer2014_01"], "k-maː")  # no asterisk: the source has none
        self.assertEqual(out["pvm_fer1999_t3_05n"], "*kuːrˀ")  # ˀ, not ʔ
        self.assertEqual(out["pvm_fer2004_02"], "rkoʔ")  # ʔ, not ˀ
        for e in self.entries:
            for mark in ("?", "*", "ˀ", "ʔ", "-", "/", "∽"):
                self.assertEqual(mark in e["form"], mark in out[pvm_stage.lexicon_id(e)], (e["id"], mark))

    def test_every_row_cites_a_source_that_was_read_with_its_locator(self):
        for e, i in zip(self.entries, self.ids):
            note = self.rows[i]["notes"]
            source = self.pvm.sources[e["source"]]
            self.assertIn(source["access_level"], pvm_stage.READ_LEVELS, i)
            for needle in (e["source"], e["id"], e["locator"], repr(e["stage_label"]), e["support"]):
                self.assertIn(needle, note, i)
            for cf in e["conflicts"]:
                self.assertIn(cf, note, i)

    def test_disputes_and_flags_travel_with_the_entry_on_the_page(self):
        for e in self.entries:
            for cf in e["conflicts"]:
                self.assertIn(f"[{cf}](#{cf.lower()})", PAGE)
                self.assertIn(f'<h3 id="{cf.lower()}">', PAGE)
            for flag in e["flags"]:
                self.assertIn(flag.replace("|", "\\|"), PAGE, e["id"])

    def test_the_two_proto_forms_of_an_etymon_are_not_merged(self):
        pairs = [(a, b) for a, b in zip(self.entries, self.entries[1:]) if a["id"].endswith("N") and b["id"] == a["id"][:-1] + "S"]
        self.assertEqual(len(pairs), 19)
        for north, south in pairs:
            self.assertNotEqual(north["form"], south["form"])
            self.assertEqual({north["stage_label"].split(" (")[-1], south["stage_label"].split(" (")[-1]}, {"nord)", "sud)"})
            self.assertIn("CF-NORTH-SOUTH-VOICING", north["conflicts"])

    def test_stage_labels_are_the_sources_own_and_not_unified(self):
        labels = {e["stage_label"] for e in self.entries}
        self.assertTrue({"PVM", "Early PVM", "PV (nord)", "PV (sud)", "proto-vietique", "Proto-Vietic"} <= labels)

    def test_pvm_rows_stay_out_of_the_existing_chain(self):
        for i in self.ids:
            self.assertEqual((self.rows[i]["translation"], self.rows[i]["mv"]), ("", ""), i)
        for i in lexicon_ids():
            self.assertEqual(self.rows[i]["pvm"], "", i)
        story = (SRC / "story.md.au").read_text(encoding="utf-8")
        self.assertNotIn("pvm_", story)

    def test_linked_lexicon_words_are_the_spelling_the_source_gives(self):
        data = build_data.Data()  # validates the links against the lexicon
        entries = {e["id"]: e for e in self.pvm.entries}
        self.assertEqual(sorted({link["lexeme_id"] for link in self.pvm.links}), ["foot_01", "rain_01"])
        for link in self.pvm.links:
            self.assertTrue(entries[link["pvm_entry"]]["viet"])
        self.assertTrue(data.pvm.links)


class PvmCodaRuleTests(unittest.TestCase):
    """The executable rules: final -s, -l (> -j) and -h (lost). Segmental only."""

    @classmethod
    def setUpClass(cls):
        cls.pvm = pvm_stage.Pvm()
        cls.entries = cls.pvm.stage_entries()
        cls.ids = [pvm_stage.lexicon_id(e) for e in cls.entries]
        cls.coda = dict(zip(cls.ids, translate("pvm_coda", cls.ids)))
        cls.printed = {pvm_stage.lexicon_id(e): e["form"] for e in cls.entries}

    def test_exactly_these_forms_change_and_they_change_only_in_the_final(self):
        changed = {i: out for i, out in self.coda.items() if out != self.printed[i]}
        self.assertEqual(
            changed,
            {
                "pvm_fer1999_t3_03n": "*kij",  # *kil, Ferlus 1999 (PV nord), not shown as PVM on the page
                "pvm_fer1999_t3_03s": "*gij",
                "pvm_fer1999_t3_07s": "*c-buːjˀ",
                "pvm_fer1999_t3_08n": "*kuːj",
                "pvm_fer1999_t3_08s": "*guːj",
                "pvm_fer1999_t3_09n": "*pa",
                "pvm_fer1999_t3_09s": "*ba",
                "pvm_fer1999_t3_07n": "*puːjˀ",
                "pvm_fer1999_t3_10n": "*tɛ",
                "pvm_fer1999_t3_10s": "*dɛ",
                "pvm_fer1999_t3_12n": "*tuːj",
                "pvm_fer1999_t3_12s": "*duːj",
                "pvm_fer2004_01": "tkaj",
            },
        )

    def test_the_page_applies_the_rules_only_to_forms_labelled_pvm(self):
        shown = re.findall(r"__@pvm_coda (pvm_\w+)__", PAGE)
        self.assertEqual(
            shown,
            [pvm_stage.lexicon_id(e) for e in self.entries if e["stage_label"] in pvm_stage.CODA_RULE_LABELS],
        )
        changed_and_shown = [i for i in shown if self.coda[i] != self.printed[i]]
        self.assertEqual(changed_and_shown, ["pvm_fer2004_01"])
        self.assertEqual(self.coda["pvm_fer2004_01"], "tkaj")  # Ferlus 2004 p.311: tkal ... > modern gáy (final -y)

    def test_rule_mechanics_on_a_final_only(self):
        cases = {
            "kuːs": "kuːj",  # -s > -lʰ > -j
            "kuːlʰ": "kuːj",
            "puːlˀ": "puːjˀ",  # the glottal constriction mark may follow the final
            "laːl": "laːj",  # an initial l is not a final
            "sɔːs": "sɔːj",
            "pah": "pa",
            "pahˀ": "paˀ",
            "siːp": "siːp",  # -p stays
            "ʔahaːm": "ʔahaːm",  # h before a vowel is not final
        }
        for printed, expected in cases.items():
            self.assertEqual(translate("pvm_coda", [f"^{printed}"])[0], expected, printed)

    def test_rule_mechanics_with_alternants_and_a_trailing_query_mark(self):
        lexicon = 'id,translation,generator,pvm\nalt,x,,"*tkaːl/tkaːs (?)"\nq,x,,"*kuːs (?)"\n'
        out = au_run(["--targets", "pvm_coda"], {"lexicon.csv": lexicon, "t.md.au": "__alt__ __q__\n"})["t.md"]
        self.assertEqual(out.strip(), "__*tkaːj/tkaːj (?)__ __*kuːj (?)__")

    def test_initials_vowels_presyllables_and_tone_are_not_touched(self):
        for i, out in self.coda.items():
            stem = self.printed[i].rstrip("ˀ")[:-1]  # everything before the final consonant
            self.assertTrue(out.rstrip("ˀ").startswith(stem), i)
            self.assertLessEqual(len(self.printed[i]) - len(out), 1, i)


class RuleTraceabilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pvm = pvm_stage.Pvm()
        cls.rules = {r["id"]: r for r in cls.pvm.rules}
        cls.tags = re.findall(r"^  # pvm-rule: (R-[A-Z0-9-]+)\s*$", YAML, flags=re.M)

    def test_every_rule_in_the_corpus_has_a_recorded_decision(self):
        self.assertEqual(sorted(pvm_stage.RULE_STATUS), sorted(self.rules))
        for rid, (status, why) in pvm_stage.RULE_STATUS.items():
            self.assertIn(status, (pvm_stage.ENCODED, pvm_stage.NOT_ENCODED), rid)
            self.assertTrue(why.strip(), rid)

    def test_the_rules_tagged_in_morphology_yaml_are_exactly_the_encoded_ones(self):
        encoded = {rid for rid, (status, _) in pvm_stage.RULE_STATUS.items() if status == pvm_stage.ENCODED}
        self.assertEqual(set(self.tags), encoded)

    def test_every_encoded_rule_rests_on_quoted_passages_of_sources_that_were_read(self):
        for rid in set(self.tags):
            rule = self.rules[rid]
            self.assertTrue(rule["evidence"], rid)
            for ev in rule["evidence"]:
                self.assertTrue(ev["quote"].strip() and ev["locator"].strip(), rid)
                self.assertIn(self.pvm.sources[ev["source"]]["access_level"], pvm_stage.READ_LEVELS, rid)

    def test_every_pvm_rule_group_is_tagged_and_every_tag_precedes_a_group(self):
        rule_part = YAML.split("\ntargets:")[0]
        groups = re.findall(r"^  (pvm_\w+):\s*$", rule_part, flags=re.M)
        self.assertEqual(groups, ["pvm_final_s_l", "pvm_final_h"])
        for g in groups:
            block = rule_part[: rule_part.index(f"\n  {g}:")]
            self.assertRegex(block.rstrip().splitlines()[-1], r"^\s+#", g)  # a comment sits directly above it
        self.assertIn("# pvm-rule: R-FINAL-S-L", YAML)

    def test_the_unencoded_rules_are_listed_with_their_reason_on_the_page(self):
        for rid, (status, why) in pvm_stage.RULE_STATUS.items():
            self.assertIn(f"`{rid}`", PAGE)
            self.assertIn(f"**{status}**", PAGE)
        self.assertEqual(PAGE.count("| `R-"), len(self.rules))


class WiringTests(unittest.TestCase):
    def test_nothing_in_the_existing_chain_reads_from_pvm(self):
        self.assertEqual(re.findall(r"convertFrom: (pvm\w*)", YAML), ["pvm"])
        self.assertLess(YAML.index("  pvm_coda:"), YAML.index("convertFrom: pvm"))
        for target in ("modern", "mv", "dn", "dt", "ipa_dn", "ipa_dt", "device_vb"):
            block = re.search(rf"^  {target}:\n((?:    .*\n|\n)+)", YAML, flags=re.M).group(1)
            self.assertNotIn("pvm", block, target)

    def test_the_page_says_there_is_no_pvm_to_mv_rule(self):
        self.assertIn("no** rule from PVM to the 1651 Middle Vietnamese forms", PAGE)

    def test_the_page_contains_no_sentence_only_lexicon_references(self):
        allowed = set(lexicon_ids(pvm=True)) | set(lexicon_ids())
        spans = re.findall(r"__@(\w+) ([a-z0-9_]+?)__", PAGE)
        self.assertGreaterEqual(len(spans), len(lexicon_ids(pvm=True)))
        for target, gloss in spans:
            self.assertIn(target, {"pvm", "pvm_coda", "modern", "dn"})
            self.assertIn(gloss, allowed)
        self.assertEqual(len(re.findall(r"__", PAGE)), 2 * len(spans))

    def test_the_new_page_is_in_the_navigation_order(self):
        order = (SRC / "order.txt").read_text(encoding="utf-8").split()
        self.assertEqual(order.index("pvm.html"), order.index("sound-change.html") + 1)


if __name__ == "__main__":
    unittest.main()
