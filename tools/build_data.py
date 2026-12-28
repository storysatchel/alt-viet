#!/usr/bin/env python3
"""Generate the Audition sources that are derived from data/.

Single source of truth: the corpus, lexicon, gloss alignment and source register
in data/ (carried over from the research handoff bundle) plus data/ancestral.tsv
and data/language_sources.tsv. This script writes:

  src/lexicon.csv          one row per lexeme/compound (ids use '_' not '-')
  src/story.md.au          the twelve segments as Audition gloss lines
  src/interlinear.md.au    word-by-word tables
  src/lexicon.md.au        the lexicon page
  src/sources.md.au        bibliography and per-segment provenance
  src/pvm.md.au            the Proto-Viet-Muong page (see tools/pvm_stage.py and data/pvm/)
  src/assets/glosses.json  id -> English gloss, for the in-page word popovers

Run `python3 tools/build_data.py` to regenerate, `--check` to verify that the
committed files are up to date (used by tests and CI).
"""
import argparse
import csv
import io
import json
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pvm_stage  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SRC = ROOT / "src"

NOT_FOR_DISPLAY = {"LEG-7", "LEG-8", "HIST-18"}  # see data/sources.json user_facing_exclusions


def au_id(bundle_id):
    """Audition's gloss grammar treats '-' as punctuation, so ids use '_'."""
    return bundle_id.replace("-", "_")


def nfc(s):
    return unicodedata.normalize("NFC", s)


def read_json(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def read_tsv(name):
    with open(DATA / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


# --------------------------------------------------------------------------
# Loading and validation
# --------------------------------------------------------------------------

class Data:
    def __init__(self):
        corpus = read_json("mythic-corpus-reconciled.json")
        self.corpus = corpus
        self.segments = corpus["segments"]
        lex = read_json("lexicon.json")
        self.lexemes = lex["lexemes"]
        self.compounds = lex["compounds"]
        self.tokens = read_tsv("gloss-segments.tsv")
        self.ancestral = read_tsv("ancestral.tsv")
        self.language_sources = read_tsv("language_sources.tsv")
        self.sources = read_json("sources.json")
        self.by_id = {l["id"]: l for l in self.lexemes}
        self.anc_by_id = {a["lexeme_id"]: a for a in self.ancestral}
        self.pvm = pvm_stage.Pvm()
        self.validate()

    def validate(self):
        by_au_id = {au_id(l["id"]): l for l in self.lexemes}
        pvm_entries = {e["id"]: e for e in self.pvm.entries}
        for link in self.pvm.links:
            lexeme = by_au_id.get(link["lexeme_id"])
            if lexeme is None:
                raise ValueError(f"pvm_links.tsv: {link['lexeme_id']} is not a lexicon entry")
            viet = pvm_entries[link["pvm_entry"]]["viet"]
            if nfc(viet) != lexeme["lemma"]:
                raise ValueError(f"pvm_links.tsv: Viet reflex {viet!r} of {link['pvm_entry']} != lemma {lexeme['lemma']!r}")
        for s in self.segments:
            for key in ("id", "vi", "en"):
                if nfc(s[key]) != s[key]:
                    raise ValueError(f"{s['id']}.{key} is not NFC")
        for a in self.ancestral:
            if a["lexeme_id"] in self.by_id:
                lemma = self.by_id[a["lexeme_id"]]["lemma"]
                if lemma != a["modern"]:
                    raise ValueError(
                        f"ancestral.tsv: {a['lexeme_id']} modern form {a['modern']!r} != lexicon lemma {lemma!r}"
                    )
            elif a["in_corpus"] == "yes":
                raise ValueError(f"ancestral.tsv: {a['lexeme_id']} marked in_corpus but not in lexicon.json")
        ids = [l["id"] for l in self.lexemes]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate lexeme ids in lexicon.json")


def segment_tokens(data, seg_id):
    return [t for t in data.tokens if t["seg_id"] == seg_id]


def compound_parts(data):
    """Compound id -> ordered lexeme ids, read from the gloss alignment."""
    parts = {}
    for t in data.tokens:
        cid = t["compound_ids"]
        if not cid:
            continue
        if ";" in cid or "," in cid:
            raise ValueError(f"multiple compound ids on one token: {cid}")
        parts.setdefault(cid, []).append(t["lexeme_id"])
    # The TSV lists tokens in order, so a compound that occurs N times has its
    # parts repeated N times; keep one occurrence.
    out = {}
    for cid, seq in parts.items():
        n = len(seq)
        expected = None
        for c in data.compounds:
            if c["id"] == cid:
                expected = len(c["parts"])
        if expected is None:
            raise ValueError(f"compound {cid} not in lexicon.json")
        if n % expected != 0:
            raise ValueError(f"compound {cid}: {n} tokens is not a multiple of {expected}")
        out[cid] = seq[:expected]
    missing = [c["id"] for c in data.compounds if c["id"] not in out]
    if missing:
        raise ValueError(f"compounds never occur in the gloss alignment: {missing}")
    for c in data.compounds:
        lemmas = [data.by_id[l]["lemma"] for l in out[c["id"]]]
        if [x.lower() for x in lemmas] != [p.lower() for p in c["parts"]]:
            raise ValueError(f"compound {c['id']}: parts {c['parts']} != aligned lemmas {lemmas}")
    return out


# --------------------------------------------------------------------------
# lexicon.csv
# --------------------------------------------------------------------------

LEXICON_HEADER = ["id", "translation", "mv", "pvm", "notes", "generator"]


def lexicon_rows(data):
    rows = []
    for l in data.lexemes:
        anc = data.anc_by_id.get(l["id"])
        note = f"{l['gloss']} ({l['pos']})"
        if l.get("han"):
            note += f"; Sino-Vietnamese, Han {l['han']}"
        rows.append([au_id(l["id"]), l["lemma"], anc["mv"] if anc else "", "", note, ""])
    for a in data.ancestral:
        if a["lexeme_id"] in data.by_id:
            continue
        rows.append([a["lexeme_id"], a["modern"], a["mv"], "", f"{a['gloss']} (attested example, not in the story)", ""])
    parts = compound_parts(data)
    for c in data.compounds:
        expr = "[" + "+".join("*" + au_id(p) for p in parts[c["id"]]) + "]"
        rows.append([au_id(c["id"]), expr, "", "", f"{c['gloss']}" + (f"; {c['note']}" if c["note"] else ""), ""])
    rows.extend(pvm_stage.lexicon_rows(data.pvm))
    return rows


def render_csv(header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return buf.getvalue()


# --------------------------------------------------------------------------
# Gloss lines
# --------------------------------------------------------------------------

def cap_tag(token, lemma):
    if token == lemma:
        return ""
    if token == lemma[:1].upper() + lemma[1:]:
        return "#CAP"
    raise ValueError(f"token {token!r} is neither {lemma!r} nor its capitalised form")


def segment_gloss(data, seg):
    """Rebuild the segment text, replacing each word with its lexeme gloss."""
    text = seg["vi"]
    pos = 0
    out = []
    for t in segment_tokens(data, seg["id"]):
        tok = t["token"]
        idx = text.find(tok, pos)
        if idx < 0:
            raise ValueError(f"{seg['id']}: token {tok!r} not found after offset {pos}")
        between = text[pos:idx]
        if between.strip(" ") != "":
            raise ValueError(f"{seg['id']}: unexpected text {between!r} before {tok!r}")
        out.append(between)
        if t["kind"] == "word":
            lemma = data.by_id[t["lexeme_id"]]["lemma"]
            out.append(au_id(t["lexeme_id"]) + cap_tag(tok, lemma))
        else:
            out.append(tok)
        pos = idx + len(tok)
    if text[pos:].strip() != "":
        raise ValueError(f"{seg['id']}: trailing text {text[pos:]!r}")
    return "".join(out)


STORY_TARGETS = "modern,dn,dt,ipa_dn,ipa_dt"  # documentation only; see ./build


def render_story(data):
    c = data.corpus
    lines = [
        f"# {c['title']}",
        "",
        f"*{c['title_vi']}*: twelve original sentences in a traditional-legend setting, written for this workshop.",
        "",
        "<div class=\"frame-note\" role=\"note\">",
        "<strong>Draft for native-speaker review.</strong> The Vietnamese is modern standard quốc ngữ, a teaching text. "
        "The alternate-history forms below it are produced by sound-change rules from the Middle Vietnamese forms in "
        "[the ancestral lexicon](sound-change.html); they are fiction, not a reconstruction of any real speech. "
        "See [the timeline](history.html) for what is documented and what is invented.",
        "</div>",
        "",
        "<fieldset class=\"view-controls\" id=\"view-controls\" hidden>",
        "<legend>Show</legend>",
        "</fieldset>",
        "",
        "Hover, tap or focus a word on the first line of a block for its gloss. Each block lists, in order: the modern "
        "standard text; the Đàng Ngoài (northern) standard; then provisional IPA for the Đàng Ngoài and the "
        "Đàng Trong standards. The Đàng Trong spelling is not shown because it is identical to the modern text "
        "(a test checks this).",
        "",
    ]
    for seg in data.segments:
        lines += [
            f"## {seg['id']}",
            "",
            f"> __{segment_gloss(data, seg)}__  ",
            f"> \"{seg['en']}\"",
            "",
        ]
    return "\n".join(lines).rstrip() + "\n"


def render_interlinear(data):
    lines = [
        "# Interlinear glosses",
        "",
        "One table per segment. Every word is a lexicon entry; the *lexeme* column is the id used in the "
        "Audition source, so two words that look alike are never confused. "
        "The last column marks Sino-Vietnamese words. The glosses are an English working translation.",
        "",
    ]
    for seg in data.segments:
        lines += [f"## {seg['id']}", "", f"{seg['vi']}", "", f"*{seg['en']}*", "",
                  "| Word | Lexeme | Gloss | POS | Sino-Vietnamese |", "| --- | --- | --- | --- | --- |"]
        for t in segment_tokens(data, seg["id"]):
            if t["kind"] != "word":
                continue
            sv = "yes" if t["sv"] else "no"
            lines.append(f"| {t['token']} | `{au_id(t['lexeme_id'])}` | {t['token_gloss']} | {t['pos']} | {sv} |")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_lexicon_page(data):
    parts = compound_parts(data)
    lines = [
        "# Lexicon",
        "",
        f"{len(data.lexemes)} lexemes and {len(data.compounds)} compounds from the story, plus "
        f"{sum(1 for a in data.ancestral if a['lexeme_id'] not in data.by_id)} attested comparison words. "
        "The *1651 model* column is filled only where a Middle Vietnamese cluster initial is documented "
        "(see [sound change](sound-change.html)); elsewhere the modern spelling is used, which does not claim the "
        "word was pronounced the same in 1651. The last two columns are generated by Audition from that column.",
        "",
        "## Words",
        "",
        "| Modern | 1651 model | Đàng Ngoài | Đàng Trong | Gloss |",
        "| --- | --- | --- | --- | --- |",
    ]
    for l in data.lexemes:
        i = au_id(l["id"])
        sv = f" SV {l['han']}" if l.get("han") else ""
        lines.append(
            f"| {l['lemma']} | __@mv {i}__ | __@dn {i}__ | __@dt {i}__ | {l['gloss']} ({l['pos']}){sv}. `{i}` |"
        )
    lines += ["", "## Compounds", "", "| Compound | Parts | Gloss |", "| --- | --- | --- |"]
    for c in data.compounds:
        i = au_id(c["id"])
        pieces = " + ".join(f"`{au_id(p)}`" for p in parts[c["id"]])
        note = f" {c['note']}" if c["note"] else ""
        lines.append(f"| __@modern {i}__ | {pieces} | {c['gloss']}.{note} |")
    lines += ["", "## Attested comparison words (not in the story)", "",
              "| Modern | 1651 model | Đàng Ngoài | Đàng Trong | Gloss |", "| --- | --- | --- | --- | --- |"]
    for a in data.ancestral:
        if a["lexeme_id"] in data.by_id:
            continue
        i = a["lexeme_id"]
        lines.append(f"| {a['modern']} | __@mv {i}__ | __@dn {i}__ | __@dt {i}__ | {a['gloss']} |")
    return "\n".join(lines).rstrip() + "\n"


# --------------------------------------------------------------------------
# Sources page
# --------------------------------------------------------------------------

def md_escape_cell(s):
    return s.replace("|", "\\|").replace("\n", " ")


def render_sources_page(data):
    src = data.sources
    grades = src["evidence_grades"]
    lines = [
        "# Sources and provenance",
        "",
        "Evidence grades describe how this project consulted a source, not how good the source is.",
        "",
        "| Grade | Meaning |", "| --- | --- |",
    ]
    for g, m in grades.items():
        lines.append(f"| {g} | {md_escape_cell(m)} |")
    lines += ["", "## Language and timeline sources", "",
              "Added for the sound-change and timeline pages. Wikipedia and Wiktionary are used here as pointers to the "
              "scholarship they cite, and the claim is graded accordingly; each should be checked against the primary work "
              "before anything is published as established.", "",
              "| ID | Source | Used for | Grade |", "| --- | --- | --- | --- |"]
    for s in data.language_sources:
        link = f"[{md_escape_cell(s['citation'])}]({s['url']})" if s["url"] else md_escape_cell(s["citation"])
        lines.append(f"| {s['id']} | {link} | {md_escape_cell(s['used_for'])} | {s['grade']} |")
    for title, key in (("Historical sources (from the research bundle)", "historical_sources"),
                       ("Legend sources (from the research bundle)", "legend_sources")):
        lines += ["", f"## {title}", "", "| ID | Source | Supports | Grade |", "| --- | --- | --- | --- |"]
        for s in src[key]:
            if s["id"] in NOT_FOR_DISPLAY:
                continue
            link = f"[{md_escape_cell(s['citation'])}]({s['url']})" if s.get("url") else md_escape_cell(s["citation"])
            lines.append(f"| {s['id']} | {link} | {md_escape_cell(s['supports'])} | {s['evidence_grade']} |")
    lines += ["", "Not shown as citations: LEG-7 (its domain no longer resolves), LEG-8 and HIST-18 "
              "(marked do-not-cite in the bundle).", "", "## Provenance of each sentence", "",
              "| Segment | Tradition and setting | Liberties taken | Cited |", "| --- | --- | --- | --- |"]
    for seg in data.segments:
        p = seg["provenance"]
        cites = ", ".join(c for c in p["citations"] if c not in NOT_FOR_DISPLAY)
        lines.append(
            f"| {seg['id']} | {md_escape_cell(p['source_motif'])} | {md_escape_cell(p['interpretive_liberties'])} | {cites} |"
        )
    return "\n".join(lines).rstrip() + "\n"


def render_glosses_json(data):
    out = {}
    for l in data.lexemes:
        out[au_id(l["id"])] = {"lemma": l["lemma"], "gloss": l["gloss"], "pos": l["pos"], "sv": bool(l["sv"])}
    for c in data.compounds:
        out[au_id(c["id"])] = {"lemma": "", "gloss": c["gloss"], "pos": "compound", "sv": False}
    for a in data.ancestral:
        if a["lexeme_id"] not in data.by_id:
            out[a["lexeme_id"]] = {"lemma": a["modern"], "gloss": a["gloss"], "pos": "", "sv": False}
    return json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + "\n"


# --------------------------------------------------------------------------

def generate(data):
    return {
        SRC / "lexicon.csv": render_csv(LEXICON_HEADER, lexicon_rows(data)),
        SRC / "story.md.au": render_story(data),
        SRC / "interlinear.md.au": render_interlinear(data),
        SRC / "lexicon.md.au": render_lexicon_page(data),
        SRC / "sources.md.au": render_sources_page(data),
        SRC / "pvm.md.au": pvm_stage.render_page(data.pvm),
        SRC / "assets" / "glosses.json": render_glosses_json(data),
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="fail if generated files differ from the committed ones")
    args = ap.parse_args(argv)
    files = generate(Data())
    stale = []
    for path, content in files.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(path.relative_to(ROOT))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    if args.check:
        if stale:
            print("out of date (run python3 tools/build_data.py):", *map(str, stale), sep="\n  ", file=sys.stderr)
            return 1
        print(f"{len(files)} generated files are up to date")
    else:
        print(f"wrote {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
