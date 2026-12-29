"""The Proto-Viet-Muong (PVM) stage: lexicon rows and the PVM page, derived from data/pvm/.

Nothing here invents a form or a rule. Every lexicon row is one entry of
data/pvm/lexicon.json, printed in the source's own notation (the `pvm` column is read
verbatim by Audition, `cell: verbatim`), with its source, locator, stage label, support level
and disputes carried in the row's notes. Which source-stated rules are executable is decided in
src/morphology.yaml (rule groups tagged `# pvm-rule: <id>`); RULE_STATUS below records, for every
rule in data/pvm/rules.json, whether it is encoded and, if not, why not.
"""
import csv
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PVM = ROOT / "data" / "pvm"
LINKS = ROOT / "data" / "pvm_links.tsv"
REPO_URL = "https://github.com/storysatchel/alt-viet/tree/main/data/pvm"

READ_LEVELS = {"full-text", "full-text-partial"}

# Entries whose stage label names a different proto-language (proto-Austroasiatic) are not
# Viet-Muong reconstructions; they stay in data/pvm/ and are not given a lexicon row.
NOT_PVM_STAGE = re.compile(r"austroasiatic", re.I)

# The stage labels, as the sources print them, to which the PVM coda rules are applied on the
# PVM page. "PV" is proto-Vietnamese in Ferlus 1992 and proto-Vietic in Ferlus 1999
# (CF-TERMINOLOGY), so the PV labels are not treated as PVM here.
CODA_RULE_LABELS = {"PVM", "Early PVM", "PVM (cited from Ferlus 2007)"}

SHORT_OVERRIDES = {
    "VU2019": "Vu 2019",
    "SID2021": "Sidwell & Alves 2021",
    "MICHAUD2004": "Michaud 2004",
    "NVT2005": "Nguyễn Văn Tài 2005",
}

ENCODED = "encoded"
NOT_ENCODED = "not encoded"

_SEGMENTAL = "tone is not modelled: the executable rules here are segmental, and the sources disagree on the mechanism (CF-TONOGENESIS-MECHANISM)."
_NOT_A_CHANGE = "not a sound change (an inventory, a table or a date), so there is nothing to execute."

# One decision per rule in data/pvm/rules.json (a test requires that none is missing).
RULE_STATUS = {
    "R-FINAL-S-L": (ENCODED, "pvm_coda via rule group pvm_final_s_l"),
    "R-FINAL-H-RETENTION": (ENCODED, "pvm_coda via rule groups pvm_final_s_l (*-lh > -j) and pvm_final_h (-h lost in Viet-Muong)"),
    "R-TONE-HAU-H": (NOT_ENCODED, _SEGMENTAL),
    "R-TONE-HAU-GLOTTAL": (NOT_ENCODED, _SEGMENTAL),
    "R-TONE-HAU-TABLE": (NOT_ENCODED, _SEGMENTAL),
    "R-TONE-FER2004-3WAY": (NOT_ENCODED, _SEGMENTAL),
    "R-TONE-FER2004-PHASES": (NOT_ENCODED, _SEGMENTAL),
    "R-TONE-FER2004-TENSE-LAX": (NOT_ENCODED, _SEGMENTAL + " It is also a hypothesis the author calls hard to evidence."),
    "R-TONE-SPLIT-DEVOICING": (NOT_ENCODED, _SEGMENTAL + " The date also differs between sources (CF-DEVOICING-DATE)."),
    "R-NASAL-SCHWA-VS-FRICTION": (NOT_ENCODED, _SEGMENTAL),
    "R-SPIRANTISATION": (NOT_ENCODED, "the sources disagree on its date and its cause (CF-SPIRANTISATION-DATE, CF-SPIRANTISATION-ORIGIN), and the outcome depends on the presyllable, which differs per etymon."),
    "R-SPIR-PRESYLLABLE": (NOT_ENCODED, "a provisional classification that the author revised for 'husked rice' (CF-GAO); it assigns tone series, which are not modelled."),
    "R-PRESYLLABLE-LOSS": (NOT_ENCODED, "its environment is the spirantisation chain above, which is not encoded."),
    "R-IMPLOSIVE-TO-NASAL": (NOT_ENCODED, "stated for the preglottalised series, which no entry in the lexicon carries, and disputed (CF-IMPLOSIVE-BILABIAL)."),
    "R-IMPLOSIVE-CHAIN-SHIFT": (NOT_ENCODED, "stated for Ferlus's 1992 proto-Vietnamese (PV), not for the PVM entries here (CF-TERMINOLOGY), and disputed (CF-IMPLOSIVE-BILABIAL)."),
    "R-IMPLOSIVE-MUONG": (NOT_ENCODED, "a Viet/Mường correspondence for preglottalised initials no entry carries (CF-IMPLOSIVE-BILABIAL)."),
    "R-INJECTIVE-B-D": (NOT_ENCODED, "the author calls the glottalisation 'encore inexpliquée'; it is placed between two other changes, not given an environment."),
    "R-CLUSTERS": (NOT_ENCODED, "its Middle Vietnamese outcomes (tl > tr, bl > gi / tr, ml > nh / l) are already the documented rules from mv to dn and dt; no PVM entry has these clusters, so PVM feeds nothing into them."),
    "R-CHRONOLOGY": (NOT_ENCODED, _NOT_A_CHANGE),
    "R-INVENTORY-FER2014": (NOT_ENCODED, _NOT_A_CHANGE),
    "R-INVENTORY-FER1982": (NOT_ENCODED, _NOT_A_CHANGE),
    "R-INVENTORY-FER1992": (NOT_ENCODED, _NOT_A_CHANGE),
    "R-VOWEL-CORRESPONDENCES": (NOT_ENCODED, "a printed correspondence table whose layout is not unambiguous; the corpus reproduces it as printed and does not interpret it."),
}


def nfc(s):
    return unicodedata.normalize("NFC", s)


def read_json(name):
    return json.loads((PVM / name).read_text(encoding="utf-8"))


class Pvm:
    def __init__(self):
        self.sources = {s["id"]: s for s in read_json("sources.json")["sources"]}
        self.entries = read_json("lexicon.json")["entries"]
        self.rules = read_json("rules.json")["rules"]
        self.conflicts = read_json("conflicts.json")["conflicts"]
        self.conflict_by_id = {c["id"]: c for c in self.conflicts}
        with LINKS.open(encoding="utf-8", newline="") as f:
            self.links = list(csv.DictReader(f, delimiter="\t"))
        self.validate()

    def validate(self):
        for e in self.entries:
            if e["source"] not in self.sources:
                raise ValueError(f"{e['id']}: unknown source {e['source']}")
            if self.sources[e["source"]]["access_level"] not in READ_LEVELS:
                raise ValueError(f"{e['id']}: source {e['source']} was not read")
            for cf in e["conflicts"]:
                if cf not in self.conflict_by_id:
                    raise ValueError(f"{e['id']}: unknown conflict {cf}")
        missing = [r["id"] for r in self.rules if r["id"] not in RULE_STATUS]
        extra = [k for k in RULE_STATUS if k not in {r["id"] for r in self.rules}]
        if missing or extra:
            raise ValueError(f"RULE_STATUS out of step with rules.json: missing {missing}, extra {extra}")
        ids = [lexicon_id(e) for e in self.stage_entries()]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate PVM lexicon ids")
        by_entry = {e["id"]: e for e in self.entries}
        for link in self.links:
            if link["pvm_entry"] not in by_entry:
                raise ValueError(f"pvm_links.tsv: unknown entry {link['pvm_entry']}")

    def stage_entries(self):
        """The entries that get a lexicon row, in corpus order."""
        return [e for e in self.entries if not NOT_PVM_STAGE.search(e["stage_label"])]

    def left_out(self):
        return [e for e in self.entries if NOT_PVM_STAGE.search(e["stage_label"])]


def lexicon_id(entry):
    """L-FER1999-T3-01N -> pvm_fer1999_t3_01n (Audition ids use '_' and no capitals)."""
    if not entry["id"].startswith("L-"):
        raise ValueError(f"unexpected entry id {entry['id']}")
    return "pvm_" + entry["id"][2:].lower().replace("-", "_")


def short_name(source):
    if source["id"] in SHORT_OVERRIDES:
        return SHORT_OVERRIDES[source["id"]]
    names = re.sub(r"\s*\(.*?\)", "", source["author"])
    surnames = [n.split()[-1] for n in re.split(r"\s+and\s+|\s*&\s*", names)]
    return f"{' & '.join(surnames)} {source['year']}"


def cite(pvm, entry):
    return f"{short_name(pvm.sources[entry['source']])}, {entry['locator']}"


def entry_note(pvm, entry):
    """The citation carried in the lexicon.csv notes cell (Audition ignores it; people and tests read it)."""
    parts = [
        f"pvm column: the form as printed in {cite(pvm, entry)} [{entry['source']}; corpus {entry['id']}]",
        f"stage label as printed: {entry['stage_label']!r}",
        f"support: {entry['support']}",
    ]
    if entry["conflicts"]:
        parts.append("disputed: " + ", ".join(entry["conflicts"]))
    if entry["flags"]:
        parts.append("flags: " + "; ".join(entry["flags"]))
    return "; ".join(parts)


def lexicon_rows(pvm):
    """Rows for src/lexicon.csv under header id,translation,mv,pvm,notes,generator."""
    return [[lexicon_id(e), "", "", e["form"], entry_note(pvm, e), ""] for e in pvm.stage_entries()]


# --------------------------------------------------------------------------
# The page
# --------------------------------------------------------------------------

def cell(s):
    return s.replace("|", "\\|").replace("\n", " ")


def anchor(conflict_id):
    return conflict_id.lower()


def conflict_links(ids):
    return ", ".join(f"[{c}](#{anchor(c)})" for c in ids)


def source_line(pvm, sid):
    s = pvm.sources[sid]
    url = s.get("url") or s.get("pdf_url")
    title = f"[{cell(s['title'])}]({url})" if url else cell(s["title"])
    return f"{short_name(s)}: {s['author']}, *{title}* ({s['access_level']})"


def forms_tables(pvm):
    lines = []
    by_source = {}
    for e in pvm.stage_entries():
        by_source.setdefault(e["source"], []).append(e)
    for sid, entries in by_source.items():
        s = pvm.sources[sid]
        lines += [f"### {short_name(s)}", "", f"{source_line(pvm, sid)}.", "",
                  "| Form as printed | Gloss | Viet reflex given | Stage label as printed | Support | Where | Notes and disputes |",
                  "| --- | --- | --- | --- | --- | --- | --- |"]
        for e in entries:
            gloss = " / ".join(g for g in (e["gloss_en"], e["gloss_fr"]) if g) or "not given"
            viet = e["viet"] or "not given"
            notes = "; ".join(e["flags"])
            if e["conflicts"]:
                notes = (notes + "; " if notes else "") + "disputed: " + conflict_links(e["conflicts"])
            lines.append(
                f"| __@pvm {lexicon_id(e)}__ | {cell(gloss)} | {cell(viet)} | {cell(e['stage_label'])} | "
                f"{e['support']} | {cell(e['locator'])} | {cell(notes)} |"
            )
        lines.append("")
    return lines


def coda_table(pvm):
    lines = ["| Form as printed | After the coda rules | Source |", "| --- | --- | --- |"]
    for e in pvm.stage_entries():
        if e["stage_label"] in CODA_RULE_LABELS:
            lines.append(f"| __@pvm {lexicon_id(e)}__ | __@pvm_coda {lexicon_id(e)}__ | {cell(cite(pvm, e))} |")
    return lines


def link_table(pvm):
    lines = ["| Story word | PVM form as printed | Source | Modern | Đàng Ngoài |", "| --- | --- | --- | --- | --- |"]
    by_entry = {e["id"]: e for e in pvm.entries}
    for link in pvm.links:
        e = by_entry[link["pvm_entry"]]
        lines.append(
            f"| `{link['lexeme_id']}` | __@pvm {lexicon_id(e)}__ | {cell(cite(pvm, e))} | "
            f"__@modern {link['lexeme_id']}__ | __@dn {link['lexeme_id']}__ |"
        )
    return lines


def rule_locators(pvm, rule):
    seen = []
    for ev in rule["evidence"]:
        item = f"{short_name(pvm.sources[ev['source']])}, {ev['locator']}"
        if item not in seen:
            seen.append(item)
    return "; ".join(seen)


def rules_table(pvm):
    lines = ["| Rule | Attributed to | What the cited passages assert (paraphrase) | Where | Support | Disputed | In Audition |",
             "| --- | --- | --- | --- | --- | --- | --- |"]
    for r in pvm.rules:
        status, why = RULE_STATUS[r["id"]]
        lines.append(
            f"| `{r['id']}` | {cell(r['attributed_to'])} | {cell(r['statement'])} | {cell(rule_locators(pvm, r))} | "
            f"{r['support']} | {conflict_links(r['conflicts']) or 'no'} | **{status}**: {cell(why)} |"
        )
    return lines


def conflict_sections(pvm):
    lines = []
    for c in pvm.conflicts:
        lines += [f'<h3 id="{anchor(c["id"])}">{c["id"]}</h3>', "", f"{c['topic']}.", ""]
        for p in c["positions"]:
            where = f" ({p['locator']})" if p.get("locator") else ""
            lines.append(f"- **{p['holder']}**{where}: {p['position']}")
        if c.get("note"):
            lines += ["", f"*Note:* {c['note']}"]
        lines.append("")
    return lines


def used_sources(pvm):
    ids = {e["source"] for e in pvm.stage_entries()}
    for r in pvm.rules:
        ids |= {ev["source"] for ev in r["evidence"]}
    return [s for s in pvm.sources.values() if s["id"] in ids]


def render_page(pvm):
    entries = pvm.stage_entries()
    left = pvm.left_out()
    lines = [
        "# Proto-Viet-Muong",
        "",
        "<div class=\"frame-note\" role=\"note\">",
        "<strong>Literal and sourced.</strong> Every form on this page is printed in the notation of the scholar who published it, "
        "with where. No form, rule or sentence here was made up for the workshop, and there is no Proto-Viet-Muong sentence anywhere "
        "on this site: none exists in any source that was read.",
        "</div>",
        "",
        f"{len(entries)} forms from {len({e['source'] for e in entries})} sources, {len(pvm.rules)} stated sound changes "
        f"(of which {sum(1 for r in pvm.rules if RULE_STATUS[r['id']][0] == ENCODED)} are executable here) and "
        f"{len(pvm.conflicts)} recorded disagreements between scholars. The data are in "
        f"[`data/pvm/`]({REPO_URL}), with the verbatim quotation behind each entry.",
        "",
        "## How to read it",
        "",
        "- **Notation is not normalised.** An asterisk is shown where the source has one and left out where it has none. "
        "`ˀ` and `ʔ` are different symbols in Ferlus; a hyphen after a presyllable (`k-ma`), brackets, `/` and `∽` "
        "alternations and `(?)` are the source's own. A `(?)` means the author doubts the form.",
        "- **The stage label is the source's.** `PV` means proto-Vietnamese in Ferlus 1992 and proto-Vietic in Ferlus 1999; "
        "Ferlus 2004 writes `PVM (=Proto-Vietic)`; Sidwell and Alves do not treat proto-Vietic as the ancestor of Viet-Muong "
        "([CF-TERMINOLOGY](#cf-terminology)). The labels are not unified.",
        "- **North and south forms are separate entries.** For nineteen etyma Ferlus 1999 prints two forms that differ only in "
        "the voicing of the initial. They are listed side by side and not merged ([CF-NORTH-SOUTH-VOICING](#cf-north-south-voicing)).",
        "- **Support:** `primary-stated` is the author's own statement in a document that was read; `primary-provisional` carries "
        "a caveat of the author's; `secondary-cited` is quoted by a later author from a work that was not read.",
        "- A blank (`not given`) means the source does not give it. Nothing is filled in.",
        "",
        "## Forms",
        "",
        "Each form is generated by Audition from the `pvm` column of `src/lexicon.csv`, which is read verbatim "
        "(`cell: verbatim`, an [upstream extension](about.html)).",
        "",
    ]
    lines += forms_tables(pvm)
    if left:
        lines += ["Left out: " + "; ".join(f"`{e['form']}` ({short_name(pvm.sources[e['source']])}, {e['stage_label']})" for e in left)
                  + ". These are proto-Austroasiatic reconstructions, an older stage than the one this page covers.", ""]
    words = len({link["lexeme_id"] for link in pvm.links})
    lines += [
        "## Where PVM meets the story lexicon",
        "",
        f"{len(pvm.links)} PVM entries are for {words} words that are in the lexicon, because the source gives a Viet reflex that is the "
        "same word with the same gloss (`data/pvm_links.tsv`; a test checks the spelling). The modern and Đàng Ngoài columns are the "
        "existing Middle Vietnamese chain, not derived from PVM.",
        "",
    ]
    lines += link_table(pvm)
    lines += [
        "",
        "## What PVM feeds into",
        "",
        "Two source-stated rules about final consonants are executable (`R-FINAL-S-L`, `R-FINAL-H-RETENTION`; target `pvm_coda`). "
        "They change only the final consonant: vowels, presyllables, initials and tone stay as printed, so the result is "
        "a partial derivation, not a Vietnamese form. They are applied here only to forms whose stage label is `PVM` or `Early PVM`, "
        "the stage the rules are stated for; a form with no final *-s*, *-l* or *-h* comes out unchanged.",
        "",
    ]
    lines += coda_table(pvm)
    lines += [
        "",
        "There is **no** rule from PVM to the 1651 Middle Vietnamese forms: no source states one that is complete enough to run on "
        "any form in the lexicon. The `mv` column stays explicit, and nothing in the existing chain (`mv`, `dn`, `dt`, the IPA targets) "
        "reads from PVM. See [Sound change](sound-change.html).",
        "",
        "## Sound changes the sources state",
        "",
        "All of them are listed, encoded or not, with the reason. A rule marked *not encoded* is a statement the workshop "
        "relies on nowhere.",
        "",
    ]
    lines += rules_table(pvm)
    lines += ["", "## Where sources disagree", ""]
    lines += conflict_sections(pvm)
    lines += ["## Sources", "", "| ID | Source | Read |", "| --- | --- | --- |"]
    for s in used_sources(pvm):
        url = s.get("url") or s.get("pdf_url")
        title = f"[{cell(s['title'])}]({url})" if url else cell(s["title"])
        lines.append(f"| {s['id']} | {cell(s['author'])} ({s['year']}), {title} | {s['access_level']} |")
    lines += ["", "Known but not read, so used for nothing here: "
              + "; ".join(f"{short_name(s)}" for s in pvm.sources.values() if s["access_level"] not in READ_LEVELS) + ".", ""]
    return "\n".join(lines).rstrip() + "\n"
