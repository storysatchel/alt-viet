"""Tests for the alt-viet workshop: data pipeline, corpus fidelity, sound change, IPA."""
import json
import re
import sys
import unicodedata
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import build_data  # noqa: E402
from helpers import SRC, au_run, lexicon_ids, translate  # noqa: E402


def story_gloss_lines():
    story = (SRC / "story.md.au").read_text(encoding="utf-8")
    return re.findall(r"^> __(.+)__  $", story, flags=re.M)


class DataPipelineTests(unittest.TestCase):
    def test_generated_files_are_up_to_date(self):
        self.assertEqual(build_data.main(["--check"]), 0)

    def test_au_id_uses_underscores(self):
        self.assertEqual(build_data.au_id("boat-01"), "boat_01")

    def test_cap_tag(self):
        self.assertEqual(build_data.cap_tag("xưa", "xưa"), "")
        self.assertEqual(build_data.cap_tag("Ngày", "ngày"), "#CAP")
        with self.assertRaises(ValueError):
            build_data.cap_tag("NGÀY", "ngày")

    def test_every_segment_gloss_is_built_from_its_text(self):
        data = build_data.Data()
        self.assertEqual(len(data.segments), 12)
        for seg in data.segments:
            gloss = build_data.segment_gloss(data, seg)
            self.assertRegex(gloss, r"[.?!]”?$", seg["id"])
            self.assertNotRegex(gloss, r"[a-z]+-\d\d", seg["id"])  # ids use '_'

    def test_ancestral_forms_belong_to_known_lexemes(self):
        data = build_data.Data()
        corpus_rows = [a for a in data.ancestral if a["in_corpus"] == "yes"]
        self.assertEqual(sorted(a["modern"] for a in corpus_rows), ["lời", "trên", "trẻ"])

    def test_source_text_is_nfc(self):
        for path in list(SRC.glob("*.au")) + [SRC / "lexicon.csv", SRC / "morphology.yaml"]:
            text = path.read_text(encoding="utf-8")
            self.assertEqual(unicodedata.normalize("NFC", text), text, path.name)


class CorpusFidelityTests(unittest.TestCase):
    """The Audition build must give back exactly the corpus text."""

    @classmethod
    def setUpClass(cls):
        cls.data = build_data.Data()
        cls.vi = [s["vi"] for s in cls.data.segments]

    def test_modern_target_reproduces_every_segment_verbatim(self):
        lines = story_gloss_lines()
        self.assertEqual(len(lines), 12)
        self.assertEqual(translate("modern", lines), self.vi)

    def test_dt_standard_reproduces_every_segment_verbatim(self):
        self.assertEqual(translate("dt", story_gloss_lines()), self.vi)

    def test_only_the_cluster_word_differs_in_dn(self):
        out = translate("dn", story_gloss_lines())
        diffs = [(s["id"], a.split(), b.split()) for s, a, b in zip(self.data.segments, out, self.vi) if a != b]
        self.assertEqual([d[0] for d in diffs], ["R04"])
        changed = [(x, y) for x, y in zip(diffs[0][1], diffs[0][2]) if x != y]
        self.assertEqual(changed, [("nhời", "lời")])


class SoundChangeTests(unittest.TestCase):
    def forms(self, gloss):
        return {t: translate(t, [gloss])[0] for t in ("mv", "dn", "dt", "modern")}

    def test_lexicon_resolves_in_every_target(self):
        ids = lexicon_ids()
        for target in ("modern", "mv", "dn", "dt", "ipa_dn", "ipa_dt", "device_vb"):
            out = translate(target, ids)
            self.assertEqual(len(out), len(ids), target)
            for i, form in zip(ids, out):
                self.assertNotIn("??", form, f"{i} in {target}")

    def test_rules_reproduce_attested_modern_spelling_for_every_entry(self):
        ids = lexicon_ids()
        self.assertEqual(translate("dt", ids), translate("modern", ids))

    def test_documented_cluster_outcomes(self):
        cases = {
            "word_01": ("mlời", "nhời", "lời", "lời"),
            "young_01": ("tlẻ", "trẻ", "trẻ", "trẻ"),
            "on_01": ("tlên", "trên", "trên", "trên"),
            "ex_heaven": ("blời", "giời", "trời", "trời"),
            "ex_moon": ("blăng", "giăng", "trăng", "trăng"),
            "ex_before": ("tlước", "trước", "trước", "trước"),
            "ex_reason": ("mlẽ", "nhẽ", "lẽ", "lẽ"),
        }
        for gloss, expected in cases.items():
            f = self.forms(gloss)
            self.assertEqual((f["mv"], f["dn"], f["dt"], f["modern"]), expected, gloss)

    def test_words_without_a_cluster_are_unchanged_in_every_standard(self):
        for gloss in ("boat_01", "river_01", "water_01"):
            self.assertEqual(len(set(self.forms(gloss).values())), 1, gloss)

    def test_changes_apply_inside_compounds_and_to_capitals(self):
        self.assertEqual(translate("mv", ["c_plea_01"])[0], "mlời khẩn cầu")
        self.assertEqual(translate("dn", ["c_plea_01"])[0], "nhời khẩn cầu")
        self.assertEqual(translate("dt", ["c_children_01"])[0], "trẻ nhỏ")
        self.assertEqual(translate("mv", ["c_children_01"])[0], "tlẻ nhỏ")
        self.assertEqual(translate("dn", ["word_01#CAP"])[0], "Nhời")
        self.assertEqual(translate("dt", ["word_01#CAP"])[0], "Lời")

    def test_a_cluster_that_is_not_syllable_initial_is_untouched(self):
        self.assertEqual(translate("dn", ["^abla"])[0], "abla")

    def test_vb_device_anchors(self):
        # Dossier section 3.4 regression anchors: a mechanical device, not history.
        pairs = {
            "and_01": "bà",
            "return_01": "bề",
            "along_01": "ben",
            "classifier_deity_01": "bị",
            "still_01": "bẫn",
            "boat_01": "thuyền",  # unchanged control
            "son_01": "Sơn",  # unchanged control
        }
        for gloss, expected in pairs.items():
            self.assertEqual(translate("device_vb", [gloss])[0], expected, gloss)
        self.assertEqual(translate("device_vb", ["return_01#CAP"])[0], "Bề")


IPA_ALLOWED = set("aeiouɛɔəɨɓɗɣɲŋʈckxfsʂzjwvhlmntpʰːˀ˥˦˧˨˩ɹ ")
COMBINING = re.compile("[\u0300-\u036f]")


class IpaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ids = lexicon_ids()
        cls.dn = dict(zip(cls.ids, translate("ipa_dn", cls.ids)))
        cls.dt = dict(zip(cls.ids, translate("ipa_dt", cls.ids)))

    def test_every_entry_converts_fully(self):
        for table in (self.dn, self.dt):
            for i, ipa in table.items():
                bad = {c for c in ipa if c not in IPA_ALLOWED}
                self.assertFalse(bad, f"{i}: {ipa!r} has unconverted {bad}")
                self.assertIsNone(COMBINING.search(ipa), f"{i}: {ipa!r}")

    def test_one_tone_letter_group_per_syllable_at_its_end(self):
        for table in (self.dn, self.dt):
            for i, ipa in table.items():
                for syl in ipa.split(" "):
                    groups = re.findall(r"[˥˦˧˨˩ˀ]+", syl)
                    self.assertEqual(len(groups), 1, f"{i}: {ipa!r}")
                    self.assertTrue(syl.endswith(groups[0]), f"{i}: {ipa!r}")

    def test_anchor_transcriptions_north(self):
        expected = {
            "boat_01": "tʰwiən˨˩",  # thuyền: huyền
            "person_01": "ŋɨəj˨˩",  # người: onset ng, diphthong ươ + glide
            "keep_01": "zɨ˧ˀ˥",  # giữ: gi = z, ngã
            "small_01": "ɲɔ˧˩˧",  # nhỏ: hỏi
            "water_01": "nɨək˧˥",  # nước: sắc, final c = k
            "one_01": "mot˨˩ˀ",  # một: nặng
            "yesteryear_01": "sɨə˧",  # xưa: ngang
            "ex_heaven": "zəːj˨˩",  # giời (north) from trời < blời
            "word_01": "ɲəːj˨˩",  # nhời
        }
        for i, ipa in expected.items():
            self.assertEqual(self.dn[i], ipa, i)

    def test_anchor_transcriptions_south(self):
        expected = {
            "keep_01": "jɨ˨˩˦",  # gi = j; ngã merges with hỏi
            "small_01": "ɲɔ˨˩˦",
            "river_01": "ʂoŋ˧",  # sông: s retroflex
            "and_01": "jaː˨˩",  # và: v = j
            "on_01": "ʈen˧",  # trên: tr retroflex
            "ex_heaven": "ʈəːj˨˩",
            "word_01": "ləːj˨˩",
        }
        for i, ipa in expected.items():
            self.assertEqual(self.dt[i], ipa, i)


class GlossAssetTests(unittest.TestCase):
    def test_every_gloss_id_in_the_story_has_a_popover_entry(self):
        glosses = json.loads((SRC / "assets" / "glosses.json").read_text(encoding="utf-8"))
        ids = set()
        for line in story_gloss_lines():
            ids |= set(re.findall(r"[a-z]+(?:_[a-z0-9]+)+", line))
        self.assertGreater(len(ids), 80)
        self.assertEqual(ids - set(glosses), set())

    def test_built_story_marks_every_word_for_the_popover(self):
        story = (SRC / "story.md.au").read_text(encoding="utf-8")
        out = au_run(["-s", "--targets", "modern,dn,ipa_dn,ipa_dt"], {"story.md.au": story})["story.md"]
        for target in ("modern", "dn", "ipa_dn", "ipa_dt"):
            self.assertIn(f'<span class="au-target au-{target}">', out)
        self.assertGreaterEqual(out.count("<x-out>"), 130 * 4)


if __name__ == "__main__":
    unittest.main()
