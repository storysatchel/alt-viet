# Handoff bundle — *The Boatkeeper's Promise* (Lời hứa của người giữ thuyền)

Corpus, English working translation, bibliography, provenance and implementation notes for the alternate-history Vietnamese language workshop. This bundle is meant to be enough to replace the demo corpus in the Chakobsa fork (tasks t_06772ccc and t_6497d5d8) without further research.

Prepared by task t_f06efc31 from t_375276a5's deliverables. The bundle is a flat directory so that `verify_package.py` runs unchanged.

## Start here

1. Read `implementation-dossier.md`. It is the single authoritative reference. §1–2 give the frame and labels, §3 the corpus contract, §4 the language, pronunciation and glossing rules, §5 provenance and rights, §7 the open gates, and Appendix D a sign-off checklist.
2. Use `mythic-corpus-reconciled.json` as the only machine-readable corpus.
3. Run `python3 verify_package.py && python3 check_bundle.py`. Both must exit 0.

## File map

| Role | File | Notes |
|---|---|---|
| **Reference** | `implementation-dossier.md` | Authoritative. Two source quotations were replaced with paraphrases in this copy (F5 and F6, to keep the bundle quote-free). Nothing else differs from t_375276a5's copy. |
| **Corpus (canonical)** | `mythic-corpus-reconciled.json` | Schema v2.0. 12 segments R01–R12 (`vi`, `en`, per-segment `provenance`, `derived_demo`), plus the 68-entry glossary and the embedded source register. |
| Corpus (plain text) | `segments.tsv`, `segments.txt` | `id<TAB>vi<TAB>en`, and a readable layout. Extracted from the JSON with `jq`. Convenience only; the JSON wins on any difference. |
| English working translation | the `en` field in the corpus; `segments.tsv` col. 3 | A meaning translation, not a word-for-word gloss. |
| Glossing | `gloss-segments.tsv`, `lexicon.json`, `glossary-reconciled.json` | 157 tokens (130 words + 27 punctuation) mapped to 90 lexemes and 26 compounds. Identity is by lexeme ID, never by surface string. |
| Bibliography and provenance | `sources.json`, `provenance-table.csv`, dossier §5 | 8 legend sources (LEG-1..8) and 18 historical sources (HIST-1..18), each with an evidence grade and a rights note. |
| Link check | `url-check-report.md`, `url-check.tsv`, `urls.txt` | See "Verification". |
| Research record (upstream) | `pod-research-memo.md`, `vietnamese-mythic-retelling.md`, `mythic-corpus.json` | Kept unchanged because the verifier hashes them and `build_package.py` rebuilds from them. |
| **Superseded, do not use** | `workshop-brief.md` | Withdrawn draft: 1427 point of divergence, "Bến Việt", unverified links. Kept only because `verify_package.py` hashes it. |
| Tooling | `verify_package.py`, `build_package.py`, `check_bundle.py` | `build_package.py` regenerates the data files. `check_bundle.py` is the bundle-level check, described below. |
| Evidence | `VERIFICATION.txt`, `CHECKSUMS.sha256`, `quotation-review.txt` | Output from the checks run at packaging time. |

## The frame in one paragraph

Point of divergence (fiction): Quang Trung survives his 1792 illness, the Tây Sơn state is not overthrown in 1802, and its promotion of the vernacular chữ Nôm continues. The story is a traditional mythic layer (*truyền thuyết*) set inside that frame, and it makes no claim about the point of divergence. The Vietnamese text is modern standard Vietnamese in quốc ngữ, labelled as the workshop's teaching transliteration. The copy-ready labels are in dossier §2.2 and the rules for what must not appear are in §1.5.

## How to replace the demo corpus

The demo corpus is the Fremen dialogue in the fork. I read the file tree of `storysatchel/chakobsa@main` and a few of its files (`order.txt`, `part-one.md.au`, `source.md.au`, `declaration.md.au`, `index.md.au`, `tests/test_gloss.py`) on 2026-12-28. I did not build or run the fork, so confirm the details below against the checkout.

What the tree shows:

- Corpus pages are Audition sources in `src/*.md.au`: `part-one`, `part-two`, `canon`, `declaration`, `greetings`, `questions`, `paradigms`, `grammar`, `lexicon`, `renderer`, `source`, `index`. `src/order.txt` lists their built pages.
- Language data is in `src/lexicon.csv` and `src/morphology.yaml`.
- `part-one.md.au` has one block per line: a speaker label, an Audition gloss string in `__…__` (lexeme#feature, e.g. `trail#PL#ALL#CAP`), then the English translation in quotation marks.
- `tests/test_gloss.py` copies `lexicon.csv`, `morphology.yaml` and a named `.md.au` into a temp directory, runs `au -s`, and asserts on the output.
- Other tests cover IPA and the TTS/Kokoro features. The Fremen assets, including the parchment and the Peterson chant images, are in `src/assets`.

Steps:

1. Replace the contents of the narrative `.md.au` pages with R01–R12, one block per segment. Use the segment ID as the label, the lexeme-based gloss string from `gloss-segments.tsv` and `lexicon.json` as the Audition source line, and the `en` text as the translation. Do not carry over any Fremen line.
2. Rebuild `lexicon.csv` from `lexicon.json` (90 lexemes, 26 compounds) and rewrite `morphology.yaml` for Vietnamese. The language is isolating, so most Fremen morphology goes. Keep tone marks and NFC (dossier §3.3 and §4.4).
3. Rewrite or remove the Fremen-specific pages (`declaration`, `canon`, `greetings`, `questions`, the chant page). Add the labels from dossier §2.2 and the frame text from §1.5.
4. Port the existing tests. The `v→b` regression anchors in dossier §3.4 are the ready-made test data (`và→bà`, `về→bề`, `ven→ben`, `vị→bị`, `vẫn→bẫn`, plus unchanged controls). They are a mechanical workshop device, not history. Label them and key identity by lexeme ID.
5. Remove or re-source the Fremen assets, the TTS wiring tuned to Fremen text, and the Peterson credit images. Do not ship pronunciation audio or IPA as verified (dossier §4.3, G4).
6. Run `verify_package.py` from this bundle before and after, and the fork's own test suite and build.

How Audition's own sound-change rules map onto this corpus is not settled here. That is part of the implementation task.

## Verification at packaging time

Run on 2026-12-28 in this directory. Full output in `VERIFICATION.txt`.

| Check | Result |
|---|---|
| `verify_package.py` (upstream gate) | 691 checks, 0 failures |
| `check_bundle.py` | 265 checks, 0 failures |
| Every segment has provenance | 12 of 12 have the six required provenance fields, at least one citation, evidence grades, and a row in `provenance-table.csv`. |
| Every citation resolves | Every segment citation, and every `LEG-n` or `HIST-n` ID in the dossier, corpus, CSV and bibliography, is a record in `sources.json`. The dossier mentions all 26 source IDs. |
| Every URL resolves | Not fully. 18 of 25 answer. HIST-2, 5, 8, 14 and 15 block scripts (403) but their DOIs are registered. HIST-3 returned 503 once. **LEG-7's domain no longer resolves**, and it is already excluded from user-facing display. Detail in `url-check-report.md`. |
| No protected source text reproduced | Partial, by these means: (1) every Vietnamese and English sentence is project-original per the upstream originality statement; (2) `check_bundle.py` listed every quoted span of six or more words, and the only quotations of a scholarly source (F5, F6) were replaced with paraphrases; the remaining spans are source titles, internal labels and this project's own text (`quotation-review.txt`); (3) exact-phrase web searches for 10 of the 12 Vietnamese sentences (R01–R05, R07, R09–R12) returned no page containing them. A search engine is not an exhaustive plagiarism check. |

## Open questions and known limitations

Details are in dossier §7.

- **G1: native-speaker review is not done.** It is required before public launch. It covers the respectfulness of `hai ngài`, `hai vị thần` and the divine address `con`, the naturalness of `lời khẩn cầu` and `đưa nhau lên cao`, and whether the story may put invented dialogue in the mouths of venerated spirits.
- **G2: licence not decided.** CC BY 4.0 is recommended for the new text. The traditional motif and names are public domain.
- **G3: no Nôm display at launch.** The characters 山精 and 水精 in the glossary are Sino-Vietnamese morpheme glosses, not attested Nôm spellings.
- **G4: pronunciation is provisional.** No audio and no verified IPA are supplied. Check against Kirby 2011 (HIST-16) and Phạm & McLeod (HIST-14), which were not read in full.
- **G5: whether to show the `v→b` derived row to learners.** Recommended: only labelled, or hidden.
- **Evidence is uneven.** The legend provenance rests on excerpt-level web sources (E3); only LEG-1 was read in full. Paywalled historical sources HIST-2, 3, 5, 8, 14, 15 and 16 were read at abstract level or less, and HIST-4 only through other sources. Do not upgrade claims past the grades in the register.
- **Never show as citations:** LEG-7 (unverified lead), LEG-8 (Wikipedia), HIST-18 (marked do-not-cite).
- **Thematic overlap.** One 2026 educational page found while spot-checking ("Cô mây trắng kể chuyện Sơn Tinh, Thủy Tinh" on thegioididong.com) also has villagers carrying elders and children to higher ground during the flood. The wording is different, so this is not reproduction, but a native reviewer may want to confirm the corpus does not echo it.
- **Small corpus.** 12 segments and 130 word tokens: enough for a demo unit, not a graded course.
- **The alternate history is a narrative device, not a prediction.**
- **Provenance of this packaging:** the t_375276a5 dossier says files live in `/home/user/.hermes/kanban/workspaces/t_086a4b5c/`. In this bundle they are all in the bundle directory.
