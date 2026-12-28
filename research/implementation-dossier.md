# The Boatkeeper's Promise — Implementation Dossier

**Alternate-history Vietnamese language workshop: canonical frame, mythic corpus, implementation notes, provenance**

| | |
|---|---|
| Package task | t_375276a5 — *Produce implementation notes and integrate corpus with citations* |
| Builds on | t_b9e2cbf8 (`pod-research-memo.md`) and t_b59ba985 (`vietnamese-mythic-retelling.md`, `mythic-corpus.json`) |
| Prepared | 2026-12-27 (PST) |
| Status | Complete for implementation. Native-speaker language/cultural review and the project licence decision remain open gates (see §7). |
| Canonical corpus | `mythic-corpus-reconciled.json` (schema v2.0; supersedes `mythic-corpus.json`; all 12 segments and original provenance fields preserved verbatim) |
| Canonical frame | §1 of this dossier, from `pod-research-memo.md` |
| Machine-readable supplements | `glossary-reconciled.json`, `lexicon.json`, `gloss-segments.tsv`, `provenance-table.csv`, `sources.json` |
| Verification | `verify_package.py` — 691 checks, 0 failures (log: `dossier-checks.txt`) |

---

## 0. How to use this dossier

This is the single implementation reference. A developer should not need to open the research memo, the retelling document, or the superseded brief. Read §1–§2 for what is true, what is fiction, and how the mythic text fits the alternate-history frame; §3 for the corpus contract; §4 for the implementation rules (language, culture, pronunciation, glossing, formatting); §5 for provenance, sources, and rights; §6 for how upstream gaps and contradictions were resolved; §7 for open review gates.

**Authority order.**

1. `mythic-corpus-reconciled.json` is the canonical machine-readable corpus. Its `segments[].vi`, `segments[].en`, and the five original provenance fields are byte-identical to `mythic-corpus.json`.
2. This dossier is the canonical statement of frame, labelling, pronunciation, glossing, and formatting rules.
3. `pod-research-memo.md` remains the citable research record for the historical facts; `vietnamese-mythic-retelling.md` remains the editorial companion for the myth layer.
4. `workshop-brief.md` is **not authoritative**. Its 1427 Ming point of divergence, "Bến Việt" boat-community lect, historical ling claims, and source links are withdrawn. Only its twelve story rows survive, and those were copy-edited into the canonical corpus (R04, R09; see §6).

**Evidence tags used throughout.** **[D]** documented fact (with a HIST source); **[C]** contested/interpretive; **[S]** speculative fiction. A source cited in brackets (e.g. HIST-1) resolves in §5.3. Evidence grades: **E1** substantial text read; **E2** abstract/metadata/partial preview; **E3** search-result excerpt only; **E4** secondary citation or orientation only.

---

## 1. The alternate-history frame (canonical)

### 1.1 The point of divergence (POD) — fiction

> **POD [S]: Quang Trung (Nguyễn Huệ, r. 1788–1792) does not die in 1792.** Surviving the fatal illness with his capacity intact, he rules to about 1810. The Tây Sơn state is not overthrown in 1802, and its promotion of the vernacular **chữ Nôm** script — in administration, education, examinations, and translation of the Confucian canon — becomes institutional practice instead of being cut off in 1792 and reversed under the Nguyễn dynasty.

Everything in that box is speculative **[S]**. It is an operational premise for the workshop, not a historical claim and not a prediction. The minimum defensible phrasing is *"Quang Trung survives the 1792 illness"* — deliberately about the illness, not about a specific diagnosis (see §1.3).

### 1.2 Documented facts a developer must not contradict

These are the real-world facts the fiction builds on. Use them as the factual floor for any on-screen explanation.

| ID | Fact | Status | Source |
|---|---|---|---|
| F1 | Quang Trung reigned 1788–1792 and died in mid-1792, aged about 40, while preparing a southern campaign against Nguyễn Ánh and nursing northern projects (large ships for war elephants, envoys to the Qing court). | [D] | HIST-1 (Taylor 2013, pp. 377–379; E1, full-text read) |
| F2 | The exact date and cause of his death are unsettled: most accounts give the night of the 29th day of the 7th lunar month (16 September 1792); Nguyễn court histories give 29th day of the 9th lunar month (13 November 1792). Modern authors have proposed a stroke without consensus. | [C] | HIST-10 (Bùi Minh Đức 2008, E1); HIST-11 (museum, E1) |
| F3 | His young son Nguyễn Quang Toản (Cảnh Thịnh) was enthroned in 1792 under Bùi Đắc Tuyên's regency; a decade of court factionalism followed while Nguyễn Ánh advanced from the south and founded the Nguyễn dynasty in 1802. | [D] | HIST-1 (pp. 379–380, 398; E1) |
| F4 | Official Vietnamese accounts associate Tây Sơn rule with Nôm in official documents, literary examinations and the propagation of learning: a Sùng Chính (Literature) Institute was established in 1791 to translate the Confucian classics into Nôm, schools were opened down to village level, and an order on compulsory Nôm use is mentioned. | [D]–official account; qualified by F5–F6 | HIST-9 (Vietnam Law Magazine 2011, E1) |
| F5 | Specialised scholarship qualifies F4: surviving Tây Sơn official documents are mostly in Chinese; Nôm usage was greater than before but surviving Nôm texts are exceptions, not representative of regime practice (paraphrase); the canon-translation project was barely under way when Quang Trung died and was not revived by his successor; the premature death is given as an important cause of these limits. | [D] qualification | HIST-2 (Dutton 2005, E2) |
| F6 | Taylor judges that no definite evidence of a Hán→Nôm shift survives because Nguyễn Phúc Ánh supposedly destroyed such materials; he nonetheless judges that a change occurred (probably useful in army communications) but that it could not have produced any significant result within Quang Trung's few years of rule (paraphrase). | [C] historical judgement | HIST-1 (pp. 378–379, E1) |
| F7 | The Nguyễn dynasty restored Classical-Chinese examinations: Gia Long's 1807 edict orders the examinations reopened after the Tây Sơn years. | [D] | HIST-6 (Bùi Anh-Chưởng, pp. 18–19, E1) |
| F8 | Nguyễn script policy kept Literary Chinese (văn ngôn / chữ Hán) in the official and examination sphere and largely confined Nôm to literary composition; Chinese script remained the dominant written form even after Nôm's invention. | [D] | HIST-6 (pp. 27–28, E1); HIST-5 (abstract, E2) |
| F9 | Minh Mạng (r. 1820–1840) in 1820 required memorials and examination compositions to use standard Kangxi-dictionary characters; his reign saw prohibitions of Nôm, and Nôm medical texts were marginalized. | [D] | HIST-3 (E2); HIST-4 (Woodside pp. 54–55, E4 secondary via HIST-3/HIST-18) |
| F10 | Nôm was never officially standardized (most active 12th–early 20th c.); characters varied by author and within a single document; modern scholars classify numerous variant forms. | [D] | HIST-7 (IRGN2673, E1); HIST-8 (abstract, E2) |
| F11 | Romanized Vietnamese was created in the 17th century (de Rhodes's 1651 dictionary). Quốc ngữ became a medium of widespread literacy under French colonial rule: Franco-Vietnamese schooling from 1879 in Cochinchina; first quốc ngữ newspaper *Gia Định Báo* in 1865; Chinese-style civil examinations ended in Tonkin in 1916 and Annam in 1919. | [D] | HIST-13 (Weng 2020, pp. 292–293, E1); HIST-12 (DeFrancis 1977 chronology, E2) |
| F12 | Standard Vietnamese is based on the northern (Hanoi) dialect. Northern dialects have six tones; central and southern dialects show tone mergers and typically four or five tones, most having merged hỏi and ngã (some north-central varieties differ). | [D] | HIST-14 (abstract, E2); HIST-15 (excerpt, E2); HIST-16 (metadata only) |
| F13 | Sino-Vietnamese vocabulary is a substantial borrowed stratum; recent counts based on dictionary entries and selected lexical sets give 25–35%, and the often-cited 70% figure is inflated and method-dependent. | [D] | HIST-17 (Alves 2024, E1) |

### 1.3 Contested points (do not present as settled)

| Point | What the sources say | Rule for copy |
|---|---|---|
| Did Quang Trung "make Nôm the official script"? | Official accounts affirm broad official use (HIST-9, E1); Dutton says the regime's Nôm use has frequently been overstated (HIST-2, E2); Taylor says the evidence was destroyed (HIST-1, E1). | State the real record as *a real but partial and fragile trend*. The AU's amplification is fiction **[S]**, labelled as such. |
| Was Tây Sơn rule anti-Confucian? | Dutton argues the regime was substantially Confucianized, relying on northern literati (Nguyễn Thiếp, Ngô Thì Nhậm) and sponsoring examinations and canon translation (HIST-2, E2). | Do not portray the AU as an anti-Confucian revolution. A longer-lived Quang Trung might have grown *more* dependent on Hán-literate literati (see §1.4). |
| When did script measures happen? | Translation project dated 1788 (HIST-2) or tied to the Sùng Chính Institute in 1791 (HIST-9); first provincial exams placed in 1789 (HIST-2). | Give a range and attribution ("late 1780s–1791, per …"), never a single precise date. |
| Death date/cause | 16 September vs 13 November 1792; illness vs stroke vs other explanations (HIST-10; HIST-11). | Say "died mid-to-late 1792 after an illness"; never assert a diagnosis or a single date. |

### 1.4 Speculative developments in the AU — fiction only

All items below are **[S]**, design proposals for the workshop; none is documented. A cited basis does not make the extrapolation true.

**Operational assumptions.** A1 [S] Quang Trung survives the 1792 illness with capacity intact and rules c. 1792–1810. A2 [S] The Tây Sơn state is not overthrown in 1802; Nguyễn Ánh's southern regime is contained (no mechanism claimed). A3 [S] The court's script policy continues and expands, but Nôm literacy does **not** become universal.

| ID | Speculative development (fiction) | Basis |
|---|---|---|
| S1 | Nôm is used more regularly in edicts and army communications; canon translation continues and yields a small vernacular canon; examinations increasingly accept or require Nôm. | Extrapolates F4–F6; low-to-medium confidence (the real programme was embryonic). |
| S2 | Making Nôm workable forces the state to standardize character use (at least in examination halls), perhaps by analogy with the 1820 Kangxi-dictionary standard. | F9 (standardization as policy instrument), F10 (why Nôm needed it); medium confidence it becomes a political issue, low on success. |
| S3 | A larger vernacular scholarly register develops: Sino-Vietnamese vocabulary continues to supply high-register terms, now written in Nôm; Nôm *lục bát* literature gains prestige; Literary Chinese remains a learned prestige register, so diglossia persists or erodes slowly. | Extrapolates F5, F8, F13 and the existing Nôm literary tradition; medium confidence. |
| S4 | The prestige pronunciation may shift away from a northern base: the court sits at Phú Xuân (Huế), its Confucian scholars are largely northern, and Quang Trung planned to move the capital to Nghệ An. A state Nôm standard could therefore favour a central/north-central sound base and show the hỏi/ngã merger of real central varieties. | F12 documents dialect facts; the phonological base choice is purely speculative. |
| S5 | Mass literacy stays limited and elite-linked unless village schools expand and the script standardizes; quốc ngữ remains a minority Catholic missionary script through the 19th century. | Follows from F10–F11 if French colonial policy does not intervene (S7); medium confidence. |
| S6 | Vernacular literature flourishes (Nôm *lục bát* verse already existed, e.g. Nguyễn Gia Thiều's *Cung Oán Ngâm Khúc*, 1790s; Nguyễn Du's *Truyện Kiều* follows under the Nguyễn). | F5/F8 and documented Nôm literary history; low confidence. |
| S7 | **Biggest unknown: French colonization.** Actual colonization (from 1858–61) brought French schooling, quốc ngữ promotion and exam abolition. If France still colonizes in the AU, Nôm could be marginalized anyway; if not, quốc ngữ's rise is not assured. | HIST-13, HIST-12. This single choice swamps every other long-run linguistic outcome. |
| S8 | Comparative analogies (Korea's Hangul/Hanja, Japan's kana/kanji) are suggestive but are **not evidence** for Vietnam. | — |

**Counterarguments the copy must not hide.** (1) The real Tây Sơn Nôm record is thin and partly destroyed; the AU extrapolates from a partial trend. (2) A longer-lived Quang Trung might have accommodated Hán-literate literati *more*, not less. (3) Nôm's lack of standardization was a structural obstacle; state standardization is unproven. (4) Survival alone does not decide the war; Nguyễn Ánh's containment is an independent assumption. (5) A stroke reading of the 1792 illness would make "survival with capacity" an assumption, not a probability. (6) Source destruction and survivorship bias mean both skepticism and enthusiasm are partly guesswork. (7) Historiographical position matters: Vietnamese official outlets tend to frame Tây Sơn as progressive/nationalist; academic accounts are more qualified. Cite both.

### 1.5 On-screen copy rules for the frame

**Must appear (exact strings recommended).**

- `Alternate-history frame (fiction): Emperor Quang Trung survives 1792; the Tây Sơn state's promotion of chữ Nôm continues (speculative).`
- `Documented history is cited; all developments after 1792 are fiction.`
- If a timeline/explainer is shown: `Real record: Quang Trung died in 1792; his son's regency fractured the court; Nguyễn Ánh reunified the country by 1802; the Nguyễn dynasty restored Classical-Chinese examinations and later restricted Nôm (sources cited).`

**Must NOT appear.**

- No `Bến Việt`, no boat-community standard, no `1427 Ming` as the workshop's point of divergence (the brief that proposed these is withdrawn; §6 R-01, R-04).
- No claim that Nôm *was* the official script in real 1792 Vietnam, or that this is "what really happened".
- No definite death date or stroke diagnosis.
- No claim that quốc ngữ is "colonial" and Nôm "national" by nature; the real history is mixed (Vietnamese scholars and officials themselves promoted quốc ngữ for literacy and nationalism; HIST-13, HIST-12).
- No anti-Chinese or ethnic framing built from the script choice: Hán script is a writing system, not modern China or Chinese people.
- No "Vietnam's missed destiny" rhetoric; do not glorify one dynasty or demean the other, and do not treat the legend as history.

---

## 2. Where the mythic retelling sits in the frame

### 2.1 Decision: traditional mythic layer, inside the frame

The retelling is a **traditional mythic layer** (*truyền thuyết*) set in the timeless **ngày xưa** register, placed **inside** the 1792 AU frame. It is not alternate-history narrative itself, and it makes no claim about the POD.

Why this is consistent:

1. **The legend predates the POD.** The Sơn Tinh–Thủy Tinh story is recorded from the 14th–15th centuries in *Việt điện u linh tập*, *Lĩnh Nam chích quái* ("Tản Viên sơn truyện") and later the *Đại Việt sử ký toàn thư* (LEG-3, LEG-6; excerpt-level evidence, E3). It is already ancient tradition in 1792 and is unaffected by Quang Trung's survival.
2. **The text makes no historical claims.** R01–R12 mention no date, no dynasty, no script, no ruler, no Chinese or Tây Sơn material. Its riverine delta village is consonant with the legend's Red River Delta setting and is deliberately region-neutral.
3. **The story would be transmitted in Nôm in the AU.** In the AU, the prestige script is chữ Nôm; the same traditional tale would circulate orally and in Nôm. The workshop's Vietnamese text is therefore a **romanized teaching transliteration in modern standard Vietnamese**, not an 1800s document and not a reconstruction of 1792 speech.
4. **The learner text is explicitly modern.** Pronunciation, spelling and grammar follow standard modern Vietnamese (northern/Hanoi-oriented neutral register) for teachability. This is a pedagogical input, labelled as such — not a claim about how people spoke under the Tây Sơn.
5. **No AU-specific content is injected into the myth.** Do not add Tây Sơn characters, Nôm-school scenes, or references to the POD to R01–R12. Optional future "in-world" framing (e.g. "as told in a Phú Xuân household, 1805") must be visibly labelled speculative and is **not recommended at launch**.

**Layering (for UI, developer copy, and documentation).**

```
Alternate-history frame (fiction, §1): Quang Trung survives 1792; chữ Nôm prestige [S]
└── Traditional mythic layer (public-domain legend; timeless ngày xưa)
    ├── Canonical text: modern standard Vietnamese in quốc ngữ = workshop teaching transliteration (NFC, full diacritics)
    ├── English working translation (meaning, not interlinear)
    ├── Optional word-by-word gloss row (explicit token-to-lexeme mapping)
    ├── Optional pronunciation guide (provisional; Hanoi reference)
    ├── Optional derived demo row v→b (mechanical workshop device, labelled fictional — not AU history)
    └── Optional Nôm display word-list (curated, expert-reviewed only; none at launch)
```

### 2.2 Required labels (copy-ready)

| Where | Label |
|---|---|
| Story header | `Traditional mythic layer (truyền thuyết) — an original retelling built on a public-domain Vietnamese legend; not a collected folk version.` |
| Frame badge | `Alternate-history frame (fiction): Emperor Quang Trung survives 1792 (speculative).` |
| Vietnamese text | `Quốc ngữ — the workshop's romanized teaching transliteration, in modern standard Vietnamese. In this fictional timeline the prestige script is chữ Nôm (speculative).` |
| English | `English — working meaning translation, not a word-by-word gloss.` |
| Derived row, if shown | `Derived form — mechanical workshop device (v→b), fictional; not historical Vietnamese and not a feature of the alternate timeline.` |
| Pronunciation, if shown | `Pronunciation — provisional guide; Hanoi reference reading; not a historical reconstruction and not an audio record.` |
| Footer / provenance | `Traditional motif and names: public domain. This text: project-original (CC BY 4.0 recommended, pending project decision). No source wording reproduced.` |
| Nôm display, if ever added | `Curated Nôm display — expert-reviewed characters, not generated.` |

### 2.3 What the mythic layer must not claim

- Not an authentic traditional version, not a variant collected from any community, not representative of Vietnamese folklore as a whole.
- Not historically true, and not the origin of a real flood custom; the closing *từ đó* ("from then on") aetiology is invented.
- Not a claim that Sơn Tinh or Thủy Tinh are historical figures. They are venerated spirits/legend figures, and the northern cult of **Tản Viên Sơn Thánh** is living religious practice (§4.2).
- The Hán characters 山精 (*Sơn Tinh*) and 水精 (*Thủy Tinh*) are Sino-Vietnamese morpheme glosses from the retelling's glossary — **not** an attested Nôm spelling of the names and not to be displayed as "the Nôm form" without expert review (§6 R-17).

---

## 3. Corpus contract

### 3.1 The twelve segments (canonical)

Stable IDs are part of the contract. Vietnamese is NFC with full diacritics and tone marks. English is a **working meaning translation**, not a word-for-word gloss.

| ID | Vietnamese (canonical input) | English working translation | Derived demo (v→b device, optional) |
|---|---|---|---|
| R01 | Ngày xưa, một người giữ thuyền sống bên dòng sông. | Long ago, a boatkeeper lived beside the river. | Ngày xưa, một người giữ thuyền sống bên dòng sông. |
| R02 | Mỗi mùa mưa, nước dâng cao và đồng lúa chìm dưới nước. | Each rainy season the water rose, and the rice fields went under. | Mỗi mùa mưa, nước dâng cao bà đồng lúa chìm dưới nước. |
| R03 | Người giữ thuyền mang một chiếc thuyền nhỏ đến chân núi. | The boatkeeper brought a small boat to the foot of the mountain. | Người giữ thuyền mang một chiếc thuyền nhỏ đến chân núi. |
| R04 | Người gọi Sơn Tinh và Thủy Tinh đến nghe lời khẩn cầu. | The boatkeeper called Sơn Tinh and Thủy Tinh to hear his plea. | Người gọi Sơn Tinh bà Thủy Tinh đến nghe lời khẩn cầu. |
| R05 | Người nói: “Xin hai ngài hãy nhìn những mái nhà ven sông.” | The boatkeeper said: “Please, both of you, look at the homes along the river.” | Người nói: “Xin hai ngài hãy nhìn những mái nhà ben sông.” |
| R06 | Sơn Tinh đặt một hòn đá trên bờ. | Sơn Tinh placed a stone on the bank. | Sơn Tinh đặt một hòn đá trên bờ. |
| R07 | Thủy Tinh đặt một dòng nước quanh hòn đá. | Thủy Tinh set a stream of water around the stone. | Thủy Tinh đặt một dòng nước quanh hòn đá. |
| R08 | Hai vị thần hỏi: “Con muốn chúng ta làm gì?” | The two spirits asked: “What do you want us to do?” | Hai bị thần hỏi: “Con muốn chúng ta làm gì?” |
| R09 | Người đáp: “Xin cho dân làng thời gian đưa nhau lên cao.” | The boatkeeper replied: “Please give the villagers time to help one another up to higher ground.” | Người đáp: “Xin cho dân làng thời gian đưa nhau lên cao.” |
| R10 | Từ đó, khi mây đen kéo về, dân làng cùng gọi nhau. | From then on, when dark clouds rolled in, the villagers called out to one another. | Từ đó, khi mây đen kéo bề, dân làng cùng gọi nhau. |
| R11 | Họ đưa trẻ nhỏ, người già và hạt giống lên nơi cao. | They carried children, elders, and seeds to higher ground. | Họ đưa trẻ nhỏ, người già bà hạt giống lên nơi cao. |
| R12 | Nước vẫn lên, nhưng không ai phải chờ một mình. | The water still rose, but no one had to wait alone. | Nước bẫn lên, nhưng không ai phải chờ một mình. |

**Ownership of edits.** R04's Vietnamese was changed from the early draft `đến nghe lời mình` to `đến nghe lời khẩn cầu` (avoids the "obey him" reading; matches "plea"). R09's English was changed from "uphill" to "up to higher ground" (matches `lên cao` / R11 `nơi cao`). All other rows are unchanged from the draft.

### 3.2 JSON schema (reconciled corpus v2.0)

Top-level fields:

| Field | Type | Requirement |
|---|---|---|
| `title`, `title_vi` | string | Preserve exactly. |
| `schema_version` | string | `2.0-reconciled`. |
| `package_task` | string | `t_375276a5`. |
| `task`, `prepared`, `status` | string | Carry upstream values (`task` stays `t_b59ba985` as provenance; do not rewrite history). |
| `source_tradition`, `originality`, `not_authentic_traditional_version`, `recommended_license` | mixed | Carry upstream values verbatim. |
| `frame` | object | `pod_id` = `QUANG-TRUNG-1792`; `premise_speculative`; `retelling_layer`; `official_script_in_au`; `learner_input_script`; `superseded_frame`. |
| `license` | object | traditional/public-domain, newly-authored/recommended licence, attribution string. |
| `language` | object | variety, orthography, SV counts, pronunciation reference. |
| `derived_demo_rule` | object | Rule text, status (**artificial device**), anchors, controls, display policy. |
| `segments` | array[12] | Ordered R01–R12; each has `id`, `vi`, `en`, `provenance` (5 upstream fields + `citations`, `evidence_grades`, `license`), `derived_demo`, `annotation_note`. |
| `glossary` | array[68] | Reconciled; each entry `term`, `qualifier`, `gloss`, `section`, `in_corpus`, `note`, `json_glossary_gloss`. |
| `sources` | object | `access_date`, `evidence_grades`, `legend_sources` (LEG-1..8), `historical_sources` (HIST-1..18), `id_crosswalk`, `user_facing_exclusions`. |
| `glossary_entry_count`, `upstream_sha256`, `reconciled_from` | mixed | Count and provenance hashes. |

**Segment-level field rules.**

- `id` matches `^R(0[1-9]|1[0-2])$`; array order is R01…R12; IDs are never renumbered.
- `vi`: Unicode **NFC**; full diacritics and tone marks; no HTML, no Markdown, no leading/trailing spaces, no double spaces, no control characters. Allowed punctuation exactly `, . : ? “ ”` (U+002C, U+002E, U+003A, U+003F, U+201C, U+201D). Quotes are curly and balanced. Text is single-line.
- `en`: UTF-8, NFC, curly quotes balanced; sentence case; mirrors the Vietnamese punctuation.
- `provenance`: five original fields (`tradition`, `regional_variants`, `source_motif`, `publication_status`, `interpretive_liberties`) remain non-empty; `citations` is a non-empty array of `LEG-*` ids that exist in `sources.legend_sources`; `evidence_grades` is derived from those sources; `license` states the motif/wording split.
- `derived_demo`: **generated**, never hand-edited; see §3.4.
- `annotation_note`: short editorial note; non-empty for every segment.

**File/encoding rules.** UTF-8 without BOM; LF newlines; trailing newline at EOF; JSON pretty-printed with 2-space indent (stable key order as emitted by `build_package.py`); no tabs in JSON. The TSV is UTF-8, tab-separated, one header row; the CSV is UTF-8, comma-separated with RFC 4180 quoting and LF line endings.

### 3.3 Text-normalization and spelling rules

- **NFC everywhere, storage and comparison.** Query strings must be NFC-normalized before search; canonical-equivalent NFD input must match. Do not store NFD.
- **Never strip diacritics** for display, search, sorting, IDs, metadata, accessibility labels, or URLs derived from text. Full Vietnamese glyph coverage is required in the font; precomposed NFC characters must render correctly.
- **`Thủy Tinh`** is canonical (modern tone-mark placement). Sources also print the older variant **`Thuỷ Tinh`**: same name, same lexeme; treat as an alias for search, but do not silently rewrite user text or the canonical corpus. Any future canonicalization must record the mapping.
- **Case** is preserved (sentence-initial capitals and proper names: `Sơn Tinh`, `Thủy Tinh`, `Hai`, `Mỗi`, `Ngày`, `Người`, `Nước`, `Từ`, `Xin`, `Con`, `Họ`). Lexeme matching is case-insensitive, display is case-preserving.
- **Punctuation is a display layer.** Token indexes and lexeme matching operate on tokens with punctuation split out; punctuation is re-attached for display only. This matters for the anchor `về,` in R10 (§3.4).
- **No silent copy-editing.** Any future change to `vi` or `en` increments a corpus revision and runs `verify_package.py`; stable IDs and translations stay aligned.

### 3.4 The derived `v→b` demo field — status and rule

**Status: retained as an artificial workshop device, not history and not the AU.** It exists only because the site's existing rule tests are anchored to it. It is **not** a sound change of 1792 or any period, **not** a feature of the alternate timeline, and **not** the retired "Bến Việt" lect. If it is shown to learners it must carry the label in §2.2. The recommended default is to keep it behind that label or omit it from learner-facing pages while keeping the data/tests.

**Rule.** NFC-normalize first. Every orthographic syllable beginning with `v` or `V` — at string start, after whitespace, or after an opening quote `“` — is written `b` or `B`. Every other position, vowel mark, tone mark, case and punctuation mark is unchanged. The rule is intentionally one illustrative mapping, not naturalistic drift.

**Regression anchors.**

| Input | Derived | Where in corpus |
|---|---|---|
| `và` | `bà` | R02, R04, R11 |
| `về` | `bề` | R10 (surfaced as `về,`) |
| `ven` | `ben` | R05 |
| `vị` | `bị` | R08 |
| `vẫn` | `bẫn` | R12 |
| `Về` | `Bề` | test only; uppercase `Về` does not occur in the narrative |

**Unchanged controls.** `bà`→`bà`, `thuyền`→`thuyền`, `Sơn`→`Sơn`.
**Normalization test.** NFD input `và về ven vị vẫn Về` canonicalizes to NFC and derives `bà bề ben bị bẫn Bề`.
**Punctuation-adjacent tokens.** R10's `về,` is anchored and derives `bề,`.
**Known collision.** Derived forms collide with real Vietnamese lexemes: `bà` "grandmother/lady", `bị` "to be affected (negative)", `bề` "side/surface", `bẫn` (unpleasant/foolish sense). Identity is by **lexeme ID** (e.g. `and-01` → `bà`), never by derived surface string. Surface `bà` in the derived row is `and-01`, not the noun "grandmother". Never infer semantic IDs from merged spellings; flag ambiguity or missing entries in the gloss layer.

### 3.5 Validation gate (run before every handoff)

`python3 verify_package.py` in the workspace must exit 0. It currently runs **691 checks** covering: 12 IDs and verbatim preservation; NFC, punctuation set, whitespace, quote balance, diacritics present; TSV token reconstruction and complete lexeme/compound resolution; 130 word tokens / 157 total tokens; SV token count; glossary count/uniqueness; source record completeness and crosswalk; every segment citation resolving; provenance CSV; derived rule anchors/controls/NFD/punctuation-adjacent; upstream file hashes unchanged; and absence of segment/source ID collision. Minimum checks any replacement implementation must also pass are listed in §4.5.

---

## 4. Implementation notes

### 4.1 Linguistic choices

**Register and voice.** Modern standard Vietnamese in a plain narrative register with the gentle cadence of folk storytelling. The only archaic or formulaic feature is the opening **`ngày xưa`** ("long ago"), the standard Vietnamese folk-narrative opener (fuller form *ngày xửa ngày xưa*). The story uses short declarative lines, concrete nouns, and a single direct-speech exchange. It does **not** imitate classical prose, 19th-century orthography, or invented archaic grammar. Historical flavour belongs to the frame (script institutions in the AU), never to fake-archaic wording.

**Why modern Vietnamese is the learner text.** The workshop teaches a modern standard as its transparent input; the AU diverges in the prestige script and institutional setting, not in a reconstructed 1792 phonology. The dossier's pronunciation guidance is therefore a modern Hanoi reference, explicitly not a reconstruction. (In-world, the tale would be transmitted in Nôm; the app's quốc ngữ is a labelled teaching transliteration.)

**Sino-Vietnamese (SV) versus native vocabulary.** SV vocabulary supplies the proper names and the respectful/formal terms; native Vietnamese supplies almost everything else. Measured on the canonical corpus (computed, see `mythic-corpus-reconciled.json.language`):

- **130 word tokens**, 90 distinct word tokens (types).
- **23 SV tokens (17.7%)**: 22 fully SV + 1 nativized (`không`).
- **15 SV types of 90 (16.7%)**.
- SV lexemes in the corpus (15): `mỗi` 每, `thuyền` 船, `Sơn` 山, `Tinh` 精, `Thủy` 水, `khẩn` 懇, `cầu` 求, `vị` 位, `thần` 神, `đáp` 答, `dân` 民, `thời` 時, `gian` 間, `từ` 自, `không` 空 (nativized).
- Explicitly **not** SV: `ngài` (native, Proto-Vietic), `đặt` (native, Proto-Vietic), `cùng` "together" (not the SV 窮 homograph), `và`, `cho`, `xin`, `hãy`.
- Unmarked words are "not confidently tagged SV", not thereby proven native. Tagging is conservative and lemma-level.

**Significance of the 25–35% figure.** HIST-17's 25–35% range is a **dictionary/lexical-set** estimate of the SV stratum in Vietnamese vocabulary, not a token-share target for a short narrative. A 130-word story with many native function words naturally has a lower token share. Do **not** inflate SV vocabulary to hit a number, and never repeat the 70% figure. In glosses, tag SV morphemes with `SV` so learners see register (SV terms here cluster in names and in the respectful register: *khẩn cầu*, *thần*, *vị*, *dân*, *thời gian*). Note that `Sơn` and `Tinh` are bound morphemes occurring only inside the proper names; the same is true of `Thủy`. The word-by-word gloss shows them as bound (`[SV, bound]`) and the compound row gives the whole-name gloss.

**Dialect and historical flavour.**

- The text is **northern-oriented neutral standard** and avoids regionally marked vocabulary: e.g. it uses `mùa mưa` ("rainy season") rather than the southern `mùa nước nổi` ("flood season"). Glosses note the alternative; do not swap it in.
- No dialect dialogue, no regional particles, no attempt to render a Mường or central dialect. The legend has Mường parallels (vua Khá; LEG-5), but this retelling is a northern-delta Kinh telling and does not speak for Mường tradition.
- The AU leaves the prestige pronunciation genuinely open (S4: Huế court, northern literati, planned capital at Nghệ An). The workshop **does not resolve it in the narrative**; it picks Hanoi as a teaching reference (§4.3) and labels the choice. An optional "central-court standard" with hỏi/ngã merger is speculative fiction, off by default (§7 G7).
- Address forms in the dialogue are modern-respectful: the boatkeeper calls the spirits **`hai ngài`** (honorific "you two") and **`hai vị thần`** (respectful classifier + "deity"); the spirits call the mortal **`con`** ("child", elder-to-younger). Older texts would use titles such as *Đại vương*; do not present these forms as ancient usage (annotation note R05, R08).

**What not to do.**

- Do not invent Nôm characters from quốc ngữ spellings; do not algorithmically convert Hán/Nôm; do not place 山精/水精 as "Nôm".
- Do not add a fictional sound change to the AU's story (the `v→b` device stays a labelled workshop artefact; §3.4).
- Do not use classical Chinese syntax, pseudo-archaic particles, or "old-style" spellings for flavour.
- Do not replace the invented role title `người giữ thuyền` with `người đưa đò` ("ferryman") — the boatkeeper is a deliberately invented character, not the ferryman of any known tale.

### 4.2 Cultural context and sensitivities

**Living tradition, not a dead text.** Sơn Tinh is venerated in northern Vietnam as **Tản Viên Sơn Thánh**, one of the *Tứ bất tử* (Four Immortal Saints); his sacred mountain Tản Viên is identified with the Ba Vì range west of the Red River Delta (Hà Nội and neighbouring provinces). Temples (*đền*, *miếu*), village festivals (*lễ hội*) honouring Tản Viên and Ngọc Hoa, and the rain/flood prayer rite (*cầu đảo*) are living practice (LEG-1 full page; LEG-2 excerpt). One regional cult worships three mountain brother-deities — Sơn Tinh with **Cao Sơn** and **Quý Minh** (*Tam vị Tản Viên Sơn Thánh*); another tradition gives him a mortal biography as **Nguyễn Tuấn** (also Nguyễn Tùng) of Lăng Xương (Phú Thọ), with the Hùng king's daughter named **Ngọc Hoa** (elsewhere **Mỵ Nương**); in *Lĩnh Nam chích quái* he is among the children of Lạc Long Quân and Âu Cơ (LEG-1, LEG-6).

**Consequences for presentation.** Treat both named spirits with respect. The retelling deliberately makes them cooperative and blames neither; keep that framing in all UI copy, images, and summaries. Do not depict Thủy Tinh as a villain, do not trivialize ritual, do not invent ritual details or claim the story explains a real contemporary custom. Do not put the invented ceremonial language into a context that implies it is a recorded prayer. The spirits' dialogue with a mortal is this project's invention and is why native-speaker cultural review is recommended before public launch.

**Genre labelling.** Vietnamese scholarship conventionally labels the story a **truyền thuyết** (legend) rather than a **thần thoại** (myth); secondary sources sometimes call it a mythologised legend (LEG-2, LEG-6). Use **"traditional mythic layer (truyền thuyết)"** in headings and explanatory text. In general or technical UI copy, "mythic layer" is acceptable as a loose category label, but do not write "thần thoại" as if it were the standard scholarly genre of this tale.

**Not authentic, not representative.** This is a new retelling built on a traditional motif. Never present it as "the traditional version", "an authentic folk telling", "collected from…", or "representative of Vietnamese folklore". Vietnamese tradition has many variants; the dossier's provenance notes record some (for the developer's background only). Credit the folk tradition generally, e.g. `Based on the Vietnamese folk legend (truyền thuyết) of Sơn Tinh and Thủy Tinh.`

**Mường variants.** Northern Mường oral variants recast the mountain figure's origin and name the water lord **vua Khá**; the flood rises until the Tản Viên massif prevails (LEG-5, secondary excerpt of a 1978 collection). Mention them with respect and without appropriation: this retelling is not a Mường version, and no Mường community has been consulted. Do not claim Mường participation or authenticity.

**Unverified lead.** A secondary web page attributes to *Giao Châu ký* a statement that Sơn Tinh and Thủy Tinh were close friends in Gia Ninh cave (LEG-7, E3, unverified). The retelling's cooperation scene does **not** depend on it; do not display LEG-7 as a citation (see §5.4).

**Political and historical sensitivities.** The Tây Sơn–Nguyễn struggle is a foundational, still-evaluated part of Vietnamese history. Official Vietnamese outlets frame the Tây Sơn as progressive and national; academic works are more qualified. The AU must read as a clearly fictional "what if", not as a claim about national destiny, and must not demean the Nguyễn dynasty, present-day Vietnam, or any ethnic group. Do not use the script choice to tell an anti-Chinese or anti-foreign story. Acknowledge that the real Tây Sơn Nôm programme was partial and fragile (HIST-2, HIST-1). Do not treat the legend as history or the Hùng kings as documented rulers.

**Language sensitivities.** Do not treat a merged hỏi/ngã variety as a corruption (HIST-14, HIST-15). Preserve both marks in writing. Do not romanticize one script (Nôm) or one romanization (quốc ngữ) as inherently emancipatory or inherently colonial; the real history is mixed (HIST-13).

### 4.3 Pronunciation guidance

**Reference variety and status.** The workshop's teaching reference is **northern/Hanoi standard Vietnamese** for the romanized teaching text. This is a **modern pedagogical reference**, not a reconstruction of c. 1800 speech and not a claim that the AU's standard would sound like Hanoi (see S4). All phonetic detail below is **provisional**: no full IPA transcription is presented as verified, no audio exists or is claimed, and any syllable-level IPA or tone contour shown in the app must be checked against a full reading of HIST-16 (Kirby 2011) and HIST-14 (Phạm & McLeod 2016) first — those were consulted at metadata/abstract level only.

**Tone marks (six-tone Hanoi reference).** Keep every diacritic; never convert tone to stress or strip it. The five tone marks and the unmarked tone:

| Tone | Mark on vowel | Unicode combining mark (for reference) | Example from the corpus | Indicative contour (Chao-style, *provisional*) |
|---|---|---|---|---|
| ngang (level) | unmarked | — | `sông`, `xưa`, `cao` | ˧ (33) |
| huyền (falling) | ` | grave U+0300 | `ngày`, `người`, `thuyền`, `bờ` | ˨˩ (21) |
| sắc (rising) | ´ | acute U+0301 | `sống`, `nước`, `lúa`, `đáp` | ˧˥ (35) |
| hỏi (dipping-rising) | ̉ | hook above U+0309 | `giữ`, `nhỏ`, `hỏi`, `khẩn` | ˧˩˧ (313; variously 312/214) |
| ngã (rising, glottalized) | ˜ | tilde U+0303 | `vẫn`, `mỗi`, `hãy`, `những` | ˧˥ʔ (rising with glottalization) |
| nặng (low falling, glottalized) | ̣ | dot below U+0323 | `một`, `đặt`, `gọi`, `vị` | ˨˩ʔ (low falling with glottalization) |

Store **NFC precomposed** characters (e.g. `ẫ`, `ỗ`, `ạ`), not combining sequences. `Thủy Tinh` uses modern tone placement; `Thuỷ Tinh` is an accepted variant spelling for search only.

**Broad orthography→IPA key (Hanoi reference, provisional).** Restricted to spellings needed for the corpus; this is a teaching approximation, not a phonetic transcription.

*Initial consonants:* `b` /ɓ/, `đ` /ɗ/, `ph` /f/, `v` /v/, `th` /tʰ/, `t` /t/, `x` /s/, `s` /ʂ/ (the s/x distinction is weakening in urban Hanoi), `d` /z/, `gi` /z/ (e.g. `giữ` /zɨ/), `l` /l/, `h` /h/, `m` /m/, `n` /n/, `nh` /ɲ/, `ng`/`ngh` /ŋ/, `c`/`k`/`q` /k/ (`qu` = /kw/), `g`/`gh` /ɣ/, `kh` /x/, `ch` /tɕ/, `tr` /tɕ/ or retroflex /tʂ/ (varies by speaker; both are often merged toward `ch` in southern speech — check before displaying), `p` /p/ (rare).

*Vowels and diphthongs:* `a` /aː/, `ă` /a/, `â` /ə̆/, `e` /ɛ/, `ê` /e/, `i`/`y` /i/, `o` /ɔ/, `ô` /o/, `ơ` /əː/, `u` /u/, `ư` /ɨ/; `ia`/`iê`/`yê` /iə/, `ua`/`uô` /uə/, `ưa`/`ươ` /ɨə/; `o`/`u` after a labial or before a vowel may be the glide /w/ (`oa`, `uê`, `thuyề`). *Final consonants and glides:* `p` /p̚/, `t` /t̚/, `c`/`ch` /k̚/, `m` /m/, `n` /n/, `ng`/`nh` /ŋ/ (final `nh` after `i`/`e`, e.g. `mình` /miŋ/), `i`/`y` /j/, `o`/`u` /w/.

**Worked examples (quasi-IPA, provisional).**

- **R01** `Ngày xưa, một người giữ thuyền sống bên dòng sông.` → `/ŋaj˨˩ sɨə˧, mot̚˨˩ʔ ŋɨəj˨˩ zɨ˧˩˧ tʰwiən˨˩ ʂoŋ˧˥ ɓen˧ zoŋ˨˩ ʂoŋ˧/`
- **R12** `Nước vẫn lên, nhưng không ai phải chờ một mình.` → `/nɨək̚˧˥ və̆n˧˥ʔ len˧, ɲɨŋ˧ xoŋ˧ aj˧ faj˧˩˧ tɕəː˨˩ mot̚˨˩ʔ miŋ˨˩/`
- **Names:** `Sơn Tinh` → `/ʂəːn˧ tɨŋ˧/`; `Thủy Tinh` → `/tʰwi˧˩˧ tɨŋ˧/` (in `thủy`, `th` /tʰ/ + glide /w/ + /i/).

These renderings are illustrative and labelled provisional in any UI. Do not generate IPA for every word mechanically from spelling; any full-corpus IPA layer needs a curated, reviewed table.

**Regional variation notes.**

- **Tones.** Northern varieties distinguish six tones, including hỏi vs ngã. Central and southern varieties typically have 4–5 tones; most have merged hỏi and ngã, and some north-central varieties behave differently (HIST-14, HIST-15). If the app allows a regional reading choice, label the variety and never mark a merged pronunciation as "wrong".
- **Consonants/rhymes.** Northern speech more consistently keeps distinctions such as `s`/`x`, `tr`/`ch`, and `r`/`d`/`gi` that vary or neutralize in central and southern varieties; some rhyme and spelling-to-sound correspondences also differ regionally. Do not display a regional map without checked sourcing; a one-line note plus the tone statement is sufficient at launch.
- **AU option (off by default, speculative).** An invented "central-court standard" in which hỏi and ngã are merged in speech is permitted only as an explicitly fictional toggle (S4). It must say that it is fiction and that real central/southern speakers do exhibit such mergers. It must not alter the canonical quốc ngữ spellings: keep both marks in writing for all corpus text.
- **TTS/audio.** No authentic recording exists or is claimed. If a Vietnamese TTS voice reads the text (or the derived demo row), label it as a synthetic approximation, not an authenticated recording of the lect; never recycle unrelated prior audio. A real Vietnamese voice reading the fictional derived spellings is doubly approximate.

### 4.4 Glossing conventions

**Three layers, kept separate.**

1. **Free working translation** — the `en` field. Canonical, idiomatic-enough English meaning. It is **not** an interlinear gloss and must never be aligned token-by-token automatically to the Vietnamese.
2. **Word-by-word gloss layer** — `gloss-segments.tsv` + `lexicon.json`. An illustrative lexical gloss generated from an explicit token-to-lexeme mapping, with an optional compound-span layer (`compound_ids`). Not idiomatic translation.
3. **Interlinear display (optional)** — a third row rendered from the gloss layer; punctuation belongs to the display layer and is removed for alignment.

**Segmentation.**

- Orthographic words are split as they appear in the corpus; **punctuation is tokenized separately** (`, . : ? “ ”`). In the TSV, every token has `token_idx`, `kind` (`word`/`punct`), and word tokens carry `lemma`, `lexeme_id`, `token_gloss`, `pos`, `sv`, `compound_ids`.
- Vietnamese writing separates syllables with spaces, not necessarily lexical words. Multi-syllable or multi-word lexemes are recorded as **compounds** with explicit spans in `lexicon.json.compounds` (26 compounds; e.g. `người giữ thuyền` = `c-boatkeeper-01`, `Sơn Tinh` = `c-son-tinh-01`, `vị thần` = `c-deity-01`, `một mình` = `c-alone-01`). The token gloss and the compound gloss are both available; choose one for display rather than mixing them silently.
- Stable **lexeme IDs** (90 lexemes) are the identity key; never use surface strings equals, especially in the derived row where `bà`, `bị`, `bề`, `bẫn` collide with real lexemes. IDs follow `<gloss-slug>-<nn>`; five anchors keep the brief's ids: `and-01` (và), `return-01` (về), `along-01` (ven), `classifier-deity-01` (vị), `still-01` (vẫn).
- Ambiguities are flagged in `lexicon.json` notes: `con` is the spirits' address to a younger person ("you (child)"), not "I"; `cùng` "together" is not the SV homograph "end"; `giống` is "seed" here, not "similar"; `một` is "one/a" and joins with `mình` for "alone"; `ngài` is native and honorific; `Sơn`/`Tinh`/`Thủy` are bound name morphemes.
- If a token has no mapping, or a compound span overlaps unexpectedly, **flag it** in the UI/data pipeline — do not infer a gloss.

**Gloss tag conventions.** `SV` = Sino-Vietnamese morpheme/lexeme (marked in the TSV and lexicon; 23 tokens). `CLF` = classifier; `CLF.RESPECT` = respectful classifier (`vị`, `classifier-deity-01`). `HON` = honorific pronoun (`ngài`); the existing id `hon-you-01` already encodes it. `HORT` = hortative particle (`hãy`). `RECP` = reciprocal (`nhau`, `each-other-01`). `PL` = plural marker (`những`, `chúng`). Bound morphemes carry `bound` in notes/gloss (`mountain [SV, bound]`). `SV` marking is lemma-level and conservative; unmarked ≠ proven native.

**Diacritics, case, punctuation.** Keep full diacritics in every gloss-layer surface, headword, and lexeme lemma (e.g. `người giữ thuyền`, `lời khẩn cầu`, `hạt giống`). Match case-insensitively but display the original case. Do not translate proper names in the interlinear layer: `Sơn Tinh` shows `Sơn` "mountain [SV, bound]" + `Tinh` "spirit [SV, bound]", with compound gloss "Mountain Spirit (proper name)"; the free translation uses the Vietnamese names (`Sơn Tinh`, `Thủy Tinh`) rather than "Mountain Spirit"/"Water Spirit" as stand-alone English names (a late copy-edit from the draft; §6 R-12).

**Glossary.** `glossary-reconciled.json` carries **68 entries** (67 from the retelling's three glossary tables + the headword `ngài` from the earlier JSON). Each entry has `term`, optional `qualifier` (e.g. "(also Nguyễn Tùng)"), `gloss`, `section` (provenance names / authored vocabulary / ritual terms), `in_corpus` (37 true / 31 false), `note`, and any previous `json_glossary_gloss`. Use `in_corpus` to filter learner-facing vocabulary from provenance-only background terms. Ritual terms (`đền`, `miếu`, `lễ hội`, `cầu đảo`, `sính lễ`, `thủy tộc`, `trị thủy`, `lũ lụt`, `Sơn thần`) are background only — do not display them as story vocabulary.

**Interlinear example (compound-span display, R01).**

```
R01   Ngày  xưa   một  người  giữ  thuyền  sống  bên   dòng  sông
      day   long-ago one person keep boat   live  beside river
      'Long ago, a boatkeeper lived beside the river.'
```
Compound-span gloss for `người giữ thuyền` = `boatkeeper [invented role title]`. Token-level glosses are the fallback; the free line is canonical.

**Interlinear example (R02), matching the workshop brief's alignment style.**

```
R02   Mỗi  mùa   mưa   nước  dâng  cao  và   đồng     lúa   chìm  dưới  nước
      each season rain  water rise  high and  field    rice  sink  under water   (gloss layer)
      'Each rainy season the water rose, and the rice fields went under.'          (free layer)
```
In the **derived** row, `bà` (from `và`) resolves to `and-01`, never to the noun "grandmother". Never display the derived row without the label in §2.2.

### 4.5 Corpus formatting requirements (developer checklist)

**Data contract.**

- [ ] Corpus stored as UTF-8 (no BOM) JSON with the schema in §3.2; 12 segments, IDs R01–R12 in order.
- [ ] Every `vi`/`en` is NFC; `vi` punctuation is limited to `, . : ? “ ”`; quotes balanced; no double spaces, leading/trailing spaces, control chars, HTML or Markdown.
- [ ] All five founding provenance fields non-empty per segment; `citations` resolve to `LEG-*` records; `license` present per segment.
- [ ] All 68 glossary entries loaded; `in_corpus` filter respected; every cited source resolves in `sources.json`.
- [ ] Every word token resolves through `gloss-segments.tsv` → `lexicon.json`; compound spans validated; ambiguity/unknown tokens flagged, never guessed.
- [ ] `derived_demo` generated by rule (`v`/`V` syllable-initial → `b`/`B`), never hand-edited; anchors and controls pass; NFD input canonicalizes; punctuation-adjacent `về,` works.
- [ ] Searches normalize query and corpus to NFC; case-insensitive with diacritics preserved; IDs, `lang="vi"`/`lang="en"`, accessible labels, and URLs keep full Unicode.
- [ ] Visible text never strips diacritics; font covers Vietnamese precomposed glyphs; small-screen wrapping keeps text legible (test at 320 px); do not auto-insert line breaks inside Vietnamese words.
- [ ] English free translation is displayed separately from gloss rows; no auto-alignment of English to Vietnamese tokens.

**Display rules.**

- Show the required labels from §2.2 wherever the corresponding layer is shown.
- Order per segment: Vietnamese input → English working translation → (optional) gloss row → (optional) derived demo row with warning → (optional) pronunciation guide labelled provisional. Do not show Nôm characters unless a curated, expert-reviewed list exists.
- Punctuation renders attached to the Vietnamese text; it is excluded from token alignment. Keep the colon, question mark, and curly quotes exactly as in the corpus.
- Search and sort use the Vietnamese text with diacritics; never fold to ASCII. "Thuỷ Tinh" should find "Thủy Tinh" only via an explicit alias, not by lossy folding.

**Tests the implementation should carry** (in addition to `verify_package.py`): NFD vs NFC query equivalence; diacritic-preserving search, i.e. tone-distinct words such as `một` and `mốt` or `và` and `vả` must not be folded together; colliding derived forms (`bà` from `và` vs real `bà`) keyed by lexeme ID; punctuation-adjacent anchor (`về,`); uppercase handling (`Sơn`, `Thủy`, `Họ`, `Mỗi`); R04/R09 copy-edit content; all 12 IDs; reading labels present; no rendering of withdrawn terms (`Bến Việt`, `1427`) in AU copy.

---

## 5. Provenance, rights, and sources

### 5.1 Per-segment provenance and licence table

Every segment draws only on the **public-domain traditional motif and names** (premodern records and oral tradition); every Vietnamese and English sentence is project-original. Modern translations and retellings are protected and were **not** copied. Evidence grades describe how the cited **provenance** source was consulted: E1 = full/substantial text read; E3 = search-result excerpt only.

| Segment | Motif | Provenance sources (grade) | Motif status | Wording status | Licence status |
|---|---|---|---|---|---|
| R01 The boatkeeper by the river | Formulaic `ngày xưa` opening; riverine delta daily life | LEG-2 (E3), LEG-6 (E3) | Public domain | Project-original | CC BY 4.0 recommended (pending) |
| R02 The rainy season | Annual flood of rice fields in the northern delta | LEG-2 (E3), LEG-3 (E3), LEG-6 (E3) | Public domain | Project-original | CC BY 4.0 recommended (pending) |
| R03 The small boat at the foot of the mountain | Sacred mountain (Tản Viên) as refuge; settlement at `chân núi` | LEG-1 (E1), LEG-4 (E3), LEG-5 (E3), LEG-6 (E3) | Public domain | Project-original | CC BY 4.0 recommended (pending) |
| R04 Summoning the two spirits | Paired spirits Sơn Tinh and Thủy Tinh as powers of mountain and water | LEG-1 (E1), LEG-3 (E3), LEG-5 (E3), LEG-6 (E3), LEG-7 (E3, unverified lead only) | Public domain | Project-original | CC BY 4.0 recommended (pending) |
| R05 The plea | Homes along the river exposed to flood | LEG-3 (E3), LEG-6 (E3) | Public domain | Project-original | CC BY 4.0 recommended (pending) |
| R06 Sơn Tinh's stone | Sơn Tinh's power over mountains and stone | LEG-3 (E3), LEG-6 (E3) | Public domain | Project-original | CC BY 4.0 recommended (pending) |
| R07 Thủy Tinh's water | Thủy Tinh's power over clouds, rain and floodwaters; water and stone in contact | LEG-3 (E3), LEG-5 (E3), LEG-6 (E3) | Public domain | Project-original | CC BY 4.0 recommended (pending) |
| R08 The spirits' question | Personal, responsive deities who answer appeals | LEG-2 (E3), LEG-3 (E3) | Public domain | Project-original | CC BY 4.0 recommended (pending) |
| R09 The request for time | Village solidarity and flood-control/communal defence | LEG-2 (E3), LEG-3 (E3), LEG-6 (E3) | Public domain | Project-original | CC BY 4.0 recommended (pending) |
| R10 The custom of calling one another | Dark clouds as storm sign; villagers rally with shouts | LEG-6 (E3) | Public domain | Project-original | CC BY 4.0 recommended (pending) |
| R11 Up to higher ground | Flight to higher ground; the mountain as refuge | LEG-5 (E3), LEG-6 (E3) | Public domain | Project-original | CC BY 4.0 recommended (pending) |
| R12 The water still rises | Annual flood as a fact of delta life; consolation in community | LEG-3 (E3), LEG-5 (E3), LEG-6 (E3) | Public domain | Project-original | CC BY 4.0 recommended (pending) |

The full `source_motif`, `tradition`, `regional_variants`, `publication_status`, `interpretive_liberties`, and `annotation_note` texts per segment are in `mythic-corpus-reconciled.json` and `provenance-table.csv`. Every invented element is recorded there: the boatkeeper and his small boat, the summons by a mortal, the stone-and-water gesture, the direct speech, the request for time and the mutual-aid pact, the invented `từ đó` aetiology, the children–elders–seeds triad and the shared-risk ending. The traditional plot (royal suitor contest, marriage to Mỵ Nương, battle and annual flood-as-revenge) is **not** retold.

### 5.2 Rights and licence matrix

| Material | Status | What the project may do |
|---|---|---|
| Sơn Tinh–Thủy Tinh traditional motif, names, and premodern Vietnamese records (*Việt điện u linh tập*, *Lĩnh Nam chích quái*, *Đại Việt sử ký toàn thư*, oral tradition) | Public domain | Use, retell, translate freely. |
| All Vietnamese and English text in R01–R12 (this retelling) | Project-original; recommended **CC BY 4.0**, attribution to the workshop project (decision pending) | Redistribute under the chosen licence; attribution string: *The Boatkeeper's Promise / Lời hứa của người giữ thuyền — original retelling for the alternate-history Vietnamese workshop, 2026*. |
| Modern translations, annotated editions, textbooks, 20th–21st-c. retellings (e.g. the Eric Henry translation on Rising Asia Journal, LEG-6; the 1978 *Truyện cổ Mường* collection behind LEG-5) | Protected | Cite only (where user-facing); **no wording copied or quoted**; do not embed, scrape, or redistribute. |
| Scholarly historical sources HIST-1…HIST-17 | © respective authors/publishers; cited for factual claims only | Short factual attribution and citation only; no reproduction of text. HIST-1's Internet Archive scan is a third-party copy — cite the CUP book, do not redistribute the scan. |
| HIST-18 (Thompson 2005 conference paper) | © author; marked **Do Not Cite Without Permission** | Orientation only; never cite in user-facing text; use HIST-3 instead. |
| LEG-7 (blog/guide page), LEG-8 (Wikipedia) | Public web / CC BY-SA; not evidence | Internal orientation only; do not display as citations; no wording reused. |
| Corpus data files (reconciled JSON, glossary, lexicon, gloss TSV, provenance CSV, sources JSON) | Project-original data | Ship with the corpus under the project licence; preserve the evidence grades and rights notes. |

**Originality statement (carry verbatim where relevant).** Every Vietnamese sentence in R01–R12 and every English translation was newly composed for this project. The unnamed boatkeeper, his summons, the two spirits' cooperative dialogue, the stone-and-water gesture, the pact, and the closing line are this project's inventions. No sentence is quoted, copied, or translated from a source text, a modern translation, a textbook, or a retelling. Traditional motif and names are public domain; modern translations and scholarship were consulted for factual provenance only and are protected.

### 5.3 Source register

**How to read the register.** IDs are unique and never collide with segment IDs: **LEG-1..LEG-8** are legend-provenance sources (upstream corpus `S1..S8`); **HIST-1..HIST-18** are historical sources (upstream memo `[R1]..[R18]`). Access date for all: 27 December 2026 unless noted. `sources.json` is the machine-readable master.

#### Legend sources (LEG)

| ID | Citation and link | Consulted (grade) | Used for | Rights / display |
|---|---|---|---|---|
| LEG-1 | Bảo tàng Lịch sử Quốc gia (Vietnam National Museum of History), "'Gốc tích' của Tản Viên Sơn Thánh vẫn là ẩn số?", 7 Jun 2011. https://baotanglichsu.vn/vi/Articles/3096/8283/goc-tich-cua-tan-vien-son-thanh-van-la-an-so.html | Full page retrieved and read (E1) | Tản Viên Sơn Thánh = Sơn Tinh; Tứ bất tử; three-brother cult (Sơn Tinh, Cao Sơn, Quý Minh); Nguyễn Tuấn of Lăng Xương (Phú Thọ) and Ngọc Hoa; Lạc Long Quân/Âu Cơ parentage | Public page; cite only; no text copied. User-facing: yes |
| LEG-2 | Nguyễn Thị Nương, "Mẫu gốc Sơn Tinh Thuỷ Tinh và sáng tạo của Hoà Vang…", Khoa Ngữ văn, ĐHSP Hà Nội. https://nguvan.hnue.edu.vn/Nghi%C3%AAn-c%E1%BB%A9u/V%C4%83n-h%E1%BB%8Dc-Vi%E1%BB%87t-Nam-trung-%C4%91%E1%BA%A1i/p/mau-goc-son-tinh-thuy-tinh-va-sang-tao-cua-hoa-vang-trong-truyen-ngan-su-tich-nhung-ngay-dep-troi-360 | Search-result excerpt only; direct fetch timed out (E3) | Mythologised legend of Hùng Vương cycle rooted in flood-fighting; records in *Lĩnh Nam chích quái*, *Việt điện u linh tập*, *Thánh Tông di thảo*; many Hà Tây variants; responsiveness to prayers in drought/flood | Public page; cite only. User-facing: yes |
| LEG-3 | "Từ truyền thuyết đi vào chính sử: Cuộc chiến Sơn Tinh, Thủy Tinh", Khoa Ngữ văn, ĐHSP Hà Nội. https://nguvan.hnue.edu.vn/Nghi%C3%AAn-c%E1%BB%A9u/V%C4%83n-h%E1%BB%8Dc-d%C3%A2n-gian/p/1772 | Search-result excerpt only; server error on fetch (E3) | *Việt điện u linh tập* and *Lĩnh Nam chích quái* as oldest records; how *Đại Việt sử ký toàn thư* differs | Public page; cite only. User-facing: yes |
| LEG-4 | Lê Minh Khai, "The Daoist-Muong view of the spirit of Mount Tản Viên", 1 Aug 2014 (blog). https://leminhkhai.wordpress.com/2014/08/01/the-daoist-muong-view-of-the-spirit-of-mount-tan-vien/ | Excerpt only, secondary blog (E3) | Tản Viên = Ba Vì range at western edge of delta; 19th-c. incorporation into Nguyễn Tùng/Nguyễn Tuấn tale | Public blog; orientation/background; cite only. User-facing: yes (risk: blog) |
| LEG-5 | "Nhóm truyện Sơn Tinh và kiểu truyện Sơn Tinh ở một số địa phương", lop6.net (quotes Bùi Thiện, *Truyện cổ Mường*, NXB Văn hóa dân tộc, 1978). https://lop6.net/nhom-truyen-son-tinh-va-kieu-truyen-son-tinh-o-mot-so-dia-phuong-11298/ | Excerpt only (E3) | Mường variants: humble birth of mountain hero; water king `vua Khá`; flood rising to peaks; Tản Viên as final refuge | Secondary page; 1978 collection protected and not inspected; descriptive fact only. User-facing: yes |
| LEG-6 | Rising Asia Journal, "Book Three: Suppressing Monsters and Spirits" (*Lĩnh Nam Chích Quái*, narrative 15 "Truyện Tản Viên", trans. Eric Henry). https://www.rajraf.org/article/book-threesuppressing-monsters-and-spirits/1262 | Excerpt only; translation protected (E3) | Rivalry over Mỵ Nương; seasonal floods in 8th–9th months; Sơn Tinh's power over mountains/stone; Thủy Tinh's power over clouds/rain/floodwater; villagers with drums and shouts | Modern translation protected — cite URL only, no wording reproduced. User-facing: yes |
| LEG-7 | mytourguide.com.vn, "Sơn Tinh". https://mytourguide.com.vn/son-tinh.html | Excerpt only (E3) | Unverified attribution to *Giao Châu ký* of friendship between the two spirits (Gia Ninh cave) | Internal lead only; do not display as citation. User-facing: **no** |
| LEG-8 | Wikipedia tiếng Việt, "Sơn Tinh – Thủy Tinh". https://vi.wikipedia.org/wiki/S%C6%A1n_Tinh_-_Th%E1%BB%A7y_Tinh | Excerpt only (E3) | Tertiary orientation only; no claim rests on it alone | Excluded as evidence; do not cite. User-facing: **no** |

*Known limitation (legend layer):* full texts of the premodern works and modern legend scholarship were not inspected; LEG-1 is the only full read. Provenance notes therefore avoid page-level citations to premodern works and quote no source wording. If the workshop needs scholarly apparatus (edition, translator, page), a library session should supply it.

#### Historical sources (HIST)

| ID | Citation (short) and link | Consulted (grade) | Supports | Rights / caveat |
|---|---|---|---|---|
| HIST-1 | Taylor, K. W. 2013. *A History of the Vietnamese*. CUP. DOI 10.1017/CBO9781139021210. Ch. 8 pp. 377–380; ch. 9 p. 398. Archive scan: https://ia801800.us.archive.org/4/items/a-history-of-the-vietnamese-by-k.-w.-taylor-z-lib.org/A%20History%20of%20the%20Vietnamese%20by%20K.%20W.%20Taylor%20(z-lib.org).pdf ; front matter: https://assets.cambridge.org/97805218/75868/frontmatter/9780521875868_frontmatter.pdf | Full-text OCR of 1097-pp. scan downloaded; passages read; pagination confirmed from CUP TOC (E1) | F1, F3, F6; S4/S6 basis | © CUP; cite only; don't redistribute scan. Page cites are TOC section ranges (scan lacks printed page numbers) |
| HIST-2 | Dutton, G. 2005. "Reassessing Confucianism in the Tây Sơn Regime (1788–1802)." *South East Asia Research* 13(2):157–183. DOI 10.5367/0000000054604506 | Crossref, publisher abstract, indexed full-text excerpts (E2) | F5; Table §1.3; dates of canon project/exams | Paywalled; whole-article range cited; page numbers for quotes unverified |
| HIST-3 | Thompson, C. M. 2010. "Sinification as Limitation…" In *Looking at It from Asia*, 393–412. Springer. DOI 10.1007/978-90-481-3676-6_13 | Crossref, indexed summary, HIST-18 orientation (E2) | F9 | Springer page HTTP 503; published chapter not read; claims limited to title/summary + HIST-18 |
| HIST-4 | Woodside, A. B. 1971. *Vietnam and the Chinese Model*. Harvard UP. Pp. 54–55 | Not accessed; via HIST-3 and HIST-18 notes (E4) | F9 (as cited) | Secondary only; verify before quoting |
| HIST-5 | Nguyễn, T.-C. & A.-C. Bùi. 2020. *J. Chinese Writing Systems* 4(3):146–160. DOI 10.1177/2513850220952175 | Crossref, abstract (E2) | F8 | Paywalled; abstract-level |
| HIST-6 | Bùi, Anh-Chưởng. n.d. (upload Sep 2023). PhD dissertation abstract, USSH/VNU. https://ussh.vnu.edu.vn/uploads/ussh/dao-tao/2023_09/bui-anh-chuong-tom-tat-luan-an.pdf | PDF downloaded and read (E1) | F7, F8 | Abstract printed no defence year; "2023" inferred from upload path; translations are memo author's |
| HIST-7 | Collins, L. & Ngô T. V. 2024. "IRGN2673: Vietnamese Hán-Nôm Normalization Guidelines." https://www.unicode.org/irg/docs/n2673-VNNormalizationGuidelines.pdf | PDF downloaded; introduction read (E1) | F10 | Technical encoding proposal, not a history monograph |
| HIST-8 | Huỳnh, Đức Du. 2025. *J. Chinese Writing Systems* 9(2):93–105. DOI 10.1177/25138502251339769 | Crossref, abstract (E2) | F10 | Paywalled; abstract-level |
| HIST-9 | *Vietnam Law Magazine*. 2011. "The state and law under the Tay Son dynasty (1776–1802)." 24 Feb 2011. http://vietnamlawmagazine.vn/the-state-and-law-under-the-tay-son-dynasty-1776-1802-4509.html | HTML downloaded and read (E1) | F4 | Government-affiliated, no byline; stronger claims qualified by HIST-1/2; historiographical position noted |
| HIST-10 | Bùi Minh Đức. 2008. "Nguyên nhân cái chết của vua Quang Trung." *Tạp chí Sông Hương*. https://tapchisonghuong.com.vn/tin-tuc/p0/c7/n544/Nguyen-nhan-cai-chet-cua-vua-Quang-Trung.html | HTML downloaded and read (E1) | F2 | Magazine, not peer-reviewed; used for disagreement, not diagnosis |
| HIST-11 | Bảo tàng Lịch sử Quốc gia. n.d. "Quang Trung qua đời vì chứng tai biến?" https://baotanglichsu.vn/vi/Articles/3098/14032/quang-trung-qua-djoi-vi-chung-tai-bien.html | HTML downloaded and read (E1) | F2 | Museum web article, n.d.; distinct from LEG-1 |
| HIST-12 | DeFrancis, J. 1977. *Colonialism and Language Policy in Viet Nam*. Mouton. ISBN 90-279-7643-0; De Gruyter DOI 10.1515/9783110802405. Preview: https://api.pageplace.de/preview/DT0400.9783110802405_A37427618/preview-9783110802405_A37427618.pdf | Preview front matter, TOC, chronology pp. xi–xii, preface (E2) | F11 chronology | Body chapters not read |
| HIST-13 | Weng, J. 2020. "End of an Era…" *European Journal of Sociology* 61(2):269–299. DOI 10.1017/S0003975620000120. PDF: https://www.jeffreyweng.com/CJKV.pdf | Author PDF downloaded; pp. 292–293 read (E1) | F11; S7; quốc ngữ caution | Author-hosted PDF of peer-reviewed article |
| HIST-14 | Phạm, B. & S. McLeod. 2016. *Int. J. Speech-Language Pathology* 18(2):122–134. DOI 10.3109/17549507.2015.1101162 | Crossref, abstract, indexed excerpts (E2) | F12 | Paywalled; abstract-level |
| HIST-15 | Brunelle, M. & J. Kirby. 2026. "Tonogenesis and the Evolution of Tone Systems." In *Wiley Blackwell Companion…*, 1–35. DOI 10.1002/9781119898023.wbcdl076 | Crossref, indexed excerpt (E2) | F12 | Paywalled; excerpt-level |
| HIST-16 | Kirby, J. P. 2011. "Vietnamese (Hanoi Vietnamese)." *JIPA* 41(3):381–392. DOI 10.1017/S0025100311000181 | Crossref metadata only (E2) | Hanoi reference description | Article text not read; verify any phonetic detail against it before publishing |
| HIST-17 | Alves, M. J. 2024. "An Updated Overview of the Austroasiatic Components of Vietnamese." *Languages* 9(12):377. DOI 10.3390/languages9120377. https://www.mdpi.com/2226-471X/9/12/377 | Open-access HTML downloaded and read (E1) | F13 | Open access (CC BY) |
| HIST-18 | Thompson, C. M. 2005. "Scripts and Medical Scripture in Vietnam…" *Thời Đại Mới* 5; conference paper, 2004. https://tapchithoidai.diendan.org/ThoiDai5/200505_MicheleThompson.pdf | PDF read in part for orientation (E4) | Orientation only; points to HIST-4 notes | **Do Not Cite Without Permission**; never user-facing; published version is HIST-3 |

*Known limitation (historical layer):* paywalled works HIST-2, HIST-3, HIST-5, HIST-8, HIST-14, HIST-15 and metadata-only HIST-16 were not read in full; HIST-4 was not accessed directly. Do not upgrade these claims beyond what the register records. No Wikipedia or encyclopedia source is used as evidence for any historical claim.

### 5.4 Display and exclusion rules

- **User-facing bibliography**: all LEG and HIST records except the exclusions below; display citation + evidence grade where the interface explains sourcing, and never present a grade-E3 excerpt-based claim as if from a full reading.
- **Never displayed as citations**: LEG-7 (unverified secondary lead), LEG-8 (Wikipedia; orientation only), HIST-18 (do-not-cite conference paper). The pipeline list is `sources.user_facing_exclusions` and is checked by `verify_package.py`.
- **Linked but not reproduced**: the Rising Asia Journal modern translation (LEG-6) and the 1978 *Truyện cổ Mường* collection referenced via LEG-5 — link/attribute only; no wording reproduced.
- **Do not conflate** LEG-1 and HIST-11: same museum domain, different articles (Tản Viên vs Quang Trung).

---

## 6. Reconciliation log — gaps and contradictions between upstream deliverables

| # | Issue | Upstream evidence | Resolution in this dossier |
|---|---|---|---|
| R-01 | **Two incompatible points of divergence.** | `workshop-brief.md`: 1427 Ming occupation, semi-autonomous river-delta polity, boat communities. `pod-research-memo.md` §1: 1792 Quang Trung survives; memo explicitly supersedes brief. Retelling §2 says "no historical claim about 1427 or any other century". | 1792 is the only frame (§1). Brief's POD, boat-community history and links are withdrawn. The retelling's §2 mention of 1427 is a negative sentence and remains true, but **app copy must not present 1427 as the workshop's POD**. No change to R01–R12 text needed. |
| R-02 | **Where does the retelling sit?** | Retelling §2/§7: "can stand as traditional mythic layer regardless of chosen POD… frame compatibility… reconcile in t_375276a5". Memo open question 1: decide inside vs outside the 1792 frame. | Decision: **traditional mythic layer inside the frame**; consistent because the legend predates 1792 and the narrative makes no POD claims (§2.1). Copy-ready labels in §2.2. |
| R-03 | **Script layer unstated.** | Memo §4.1: AU prestige script is Nôm; quốc ngữ learner input must be labelled an AU teaching transliteration; do not synthesize Nôm. Retelling calls quốc ngữ the "authored input" without the AU label. | Label added (§2.2). 山精/水精 are Hán glosses, not Nôm (§2.3, §6 R-17). No algorithmic Nôm anywhere. |
| R-04 | **Retired invented sound change.** | Brief: `v→b` merger, lect name "Bến Việt", historical-sounding framing. Memo §4.2: do not present invented sound changes as historically motivated; if kept label artificial. Corpus glossary still lists `ven→ben` etc. as "workshop anchor". | Rule retained **only** as a mechanical workshop device for existing rule tests; anchors verified (§3.4). Status: fictional, not AU history, not Tây Sơn. **"Bến Việt" name retired.** The corpus anchor notes remain consistent with a mechanical test. |
| R-05 | **Anchor `về` appears "missing".** | Retelling §3: `về` appears in R10. Naive token check on whitespace fails because R10 has `về,` attached to a comma. | Verified present punctuation-adjacent; tokenization must split punctuation and match on stripped tokens; `verify_package.py` asserts `về` + following comma in R10 and R10 derives `kéo bề,`. |
| R-06 | **Glossary counts disagree.** | Retelling metadata/JSON say "48-entry glossary"; the retelling's own three glossary tables contain **67** entries. JSON lacks 21 terms present in the md, and merges `lên cao / nơi cao` and `ngài`/`hai ngài` differently. | Reconciled **68-entry** glossary (`glossary-reconciled.json`, and in the reconciled corpus): 67 md rows + `ngài` headword; `lên cao` and `nơi cao` kept separate; `hai ngài` kept. All 48 old JSON terms are covered. Old files left untouched for history. |
| R-07 | **Source-ID collision.** | Memo cites sources as `[R1]…[R18]`; corpus segments are `R01…R12` — `R1` vs `R01` is a foot-gun in code and prose. | Renamed source IDs **LEG-1..8** and **HIST-1..18**, with explicit crosswalk (`S1..S8`, `R1..R18`) in `sources.json` and reconciled corpus. Verified no segment/source ID overlap. |
| R-08 | **Per-segment provenance had no citation list or licence field.** | Corpus `publication_status` says "public domain / original" per segment, but no source ids and no licence field; provenance CSV is new. | Added `provenance.citations`, `evidence_grades`, `license` per segment, plus `provenance-table.csv` (§5.1). |
| R-09 | **Genre label drifts.** | Memo §4.3 calls the material "myths/legends" loosely. Retelling §7.2 distinguishes *truyền thuyết* (legend) from *thần thoại* (myth) and recommends keeping the distinction. | Standard label: **"traditional mythic layer (truyền thuyết)"**. Do not use *thần thoại* as the scholarly genre label in pedagogical text. |
| R-10 | **Pronunciation deferred.** | Retelling §7.5: no IPA supplied; any layer should follow implementation notes (this task). Memo §4.2: choose/label Hanoi reference, keep tone marks, don't fabricate. | §4.3 supplies provisional quasi-IPA guidance, tone table, regional notes, and required labels; exact contours/syllable IPA marked for checking against HIST-16/HIST-14 before publication. |
| R-11 | **Evidence quality is uneven and Wikipedia rule differs.** | Corpus: S1 full read; S2–S8 excerpts. Memo: mixed E1/E2/E3/E4 and "No Wikipedia citations"; corpus used Wikipedia (S8) "orientation only". | Evidence grades E1–E4 assigned to every source; per-segment grades derived. LEG-8 (Wikipedia), LEG-7 (lead), HIST-18 (do-not-cite) excluded from user-facing bibliography; verified no claim rests on LEG-8 alone. |
| R-12 | **English naming in R04.** | Brief: "called Mountain Spirit and Water Spirit". Retelling/reconciled corpus: "called Sơn Tinh and Thủy Tinh" (names kept in English; matches "Sơn Tinh"/"Thủy Tinh" in R06/R07). | Canonical = reconciled corpus. Interlinear glosses still decompose the names; free translation uses the names. |
| R-13 | **Sino-Vietnamese share vs actual corpus.** | Memo §4.3 requires marking SV morphemes and says "25–35%, not 70%". Corpus has no SV tagging. Measured here: 23/130 tokens = 17.7% (15/90 types). | Not a contradiction: 25–35% is a dictionary/lexical-set estimate (HIST-17), not a token-share target. SV tags added (lexicon, TSV); actual counts published in `language`; never inflate text or quote 70%. |
| R-14 | **Nôm spelling of names not established.** | Corpus glossary gives Hán 山精 (Sơn Tinh), 水精 (Thủy Tinh); memo forbids algorithmic Nôm. A reader could mistake these for Nôm forms. | Declared: these are Sino-Vietnamese morpheme glosses, not an attested Nôm spelling nor a Nôm text (§2.3, §4.1). No Nôm display at launch. |
| R-15 | **Dates for Tây Sơn script measures vary.** | Memo Table 2: translation project dated 1788 (HIST-2) or Sùng Chính Institute 1791 (HIST-9); first provincial exams 1789 (HIST-2). | Copy rule: give ranges and attribution ("late 1780s–1791, per …"); no single precise date. |
| R-16 | **Rights were described in prose, not as a matrix.** | Retelling §1/§6 recommends CC BY 4.0 pending; memo silent on licences; sources vary (public page, paywalled, protected translation, do-not-cite). | §5.2 rights matrix; §5.3 per-source rights column; `license` fields in corpus; user-facing exclusions enforced. |
| R-17 | **Museum domain look-alike.** | LEG-1 (baotanglichsu.vn, …3096/8283, Tản Viên) and HIST-11 (baotanglichsu.vn, …3098/14032, Quang Trung) are different articles on the same site. | Separate IDs and titles; don't conflate; documented in both records' limits. |
| R-18 | **Draft provenance / brief citations unreliable.** | `workshop-brief.md` carries unverified links ([2], [9], [12], [15]) and earlier board comments retract claims about them. | All brief citations and historical claims discarded; nothing from the brief is cited in this package except the 12 story rows, as copy-edited by the retelling. |

No upstream *content* was silently overwritten: the original `workshop-brief.md`, `vietnamese-mythic-retelling.md`, `mythic-corpus.json`, and `pod-research-memo.md` remain in the workspace and their SHA-256 hashes are recorded in the reconciled corpus and Appendix C.

---

## 7. Open gates and known limitations

| Gate | What is needed | Status / default |
|---|---|---|
| G1 Native-speaker language and cultural review | A native speaker, ideally familiar with Vietnamese folk-belief etiquette, should confirm (a) respectfulness of `hai ngài`, `hai vị thần`, and the divine address `con`; (b) naturalness of `lời khẩn cầu` (R04) and `đưa nhau lên cao` (R09); (c) whether naming no specific mountain/village is acceptable; (d) that the invented dialogue with venerated spirits is presented respectfully. | **Required before public launch.** Not performed here; the retelling was composed carefully but unreviewed. |
| G2 Licence decision | Release the project-original Vietnamese and English text under CC BY 4.0 (recommended) or the project's default licence. | Pending project decision; all copy says "recommended (pending)". |
| G3 Nôm display | If Nôm is ever shown: curated expert-reviewed Unicode word list, Nôm-capable font, encoding/normalization review (HIST-7), no algorithmic generation. | None at launch; data supports no Nôm. |
| G4 Phonetics verification | Check tone contours and any syllable-level IPA against a full reading of HIST-16 and HIST-14. | Current §4.3 guidance is **provisional**; label as such. |
| G5 Derived demo row on public UI | Decide whether the `v→b` mechanical demo row is displayed to learners (labelled) or kept only in data/tests. | Recommended: labelled only, or off for learners; never presented as history/AU. |
| G6 Scholarly apparatus for legend | Premodern editions, translators and page numbers for *Việt điện u linh tập*, *Lĩnh Nam chích quái*, *Đại Việt sử ký toàn thư* were not inspected (LEG-2..8 excerpt-level; LEG-1 full). | Acceptable for this workshop; if scholarly citations are needed, run a library session. |
| G7 Optional central-court standard | Speculative AU option merging hỏi/ngã in speech (S4). | Off by default; if ever added: explicit fiction label, canonical spellings unchanged. |
| G8 Fact/speculation boundary in copy | Every page that explains the AU must carry the §1.5 labels and avoid the "must NOT appear" list. | Mandatory for implementation; check with tests/screenshots. |

**Known implementation limitations.** No audio and no verified IPA transcription are supplied. The corpus is 12 short segments (130 word tokens), enough for a demo unit, not a graded course. The legend provenance rests largely on excerpt-level web sources (E3) and the retelling's own annotation; it is not a folklore-studies edition. The historical evidence is uneven (see §5.3); several claims are abstract-level (E2), and HIST-4 is secondary only. The AU is a narrative device, not a prediction.

---

## Appendix A — Canonical corpus at a glance

| ID | Vietnamese | English working translation |
|---|---|---|
| R01 | Ngày xưa, một người giữ thuyền sống bên dòng sông. | Long ago, a boatkeeper lived beside the river. |
| R02 | Mỗi mùa mưa, nước dâng cao và đồng lúa chìm dưới nước. | Each rainy season the water rose, and the rice fields went under. |
| R03 | Người giữ thuyền mang một chiếc thuyền nhỏ đến chân núi. | The boatkeeper brought a small boat to the foot of the mountain. |
| R04 | Người gọi Sơn Tinh và Thủy Tinh đến nghe lời khẩn cầu. | The boatkeeper called Sơn Tinh and Thủy Tinh to hear his plea. |
| R05 | Người nói: “Xin hai ngài hãy nhìn những mái nhà ven sông.” | The boatkeeper said: “Please, both of you, look at the homes along the river.” |
| R06 | Sơn Tinh đặt một hòn đá trên bờ. | Sơn Tinh placed a stone on the bank. |
| R07 | Thủy Tinh đặt một dòng nước quanh hòn đá. | Thủy Tinh set a stream of water around the stone. |
| R08 | Hai vị thần hỏi: “Con muốn chúng ta làm gì?” | The two spirits asked: “What do you want us to do?” |
| R09 | Người đáp: “Xin cho dân làng thời gian đưa nhau lên cao.” | The boatkeeper replied: “Please give the villagers time to help one another up to higher ground.” |
| R10 | Từ đó, khi mây đen kéo về, dân làng cùng gọi nhau. | From then on, when dark clouds rolled in, the villagers called out to one another. |
| R11 | Họ đưa trẻ nhỏ, người già và hạt giống lên nơi cao. | They carried children, elders, and seeds to higher ground. |
| R12 | Nước vẫn lên, nhưng không ai phải chờ một mình. | The water still rose, but no one had to wait alone. |

## Appendix B — Pronunciation quick sheet (provisional, Hanoi reference)

- **Tone marks retained; NFC precomposed characters.** ngang (unmarked) · huyền (`) · sắc (´) · hỏi (̉) · ngã (˜) · nặng (̣). Never strip or convert tone to stress.
- **Key spellings in this corpus:** `ng`/`ngh` /ŋ/, `nh` /ɲ/ (initial) or final /ŋ/ after `i`/`e`, `đ` /ɗ/, `b` /ɓ/, `ph` /f/, `th` /tʰ/, `kh` /x/, `x` /s/, `s` /ʂ/ (weakening contrast in urban speech), `d`/`gi` /z/, `ch` /tɕ/, `tr` /tɕ~tʂ/ (variable), `qu` /kw/, `giữ` /zɨ/, `ơ` /əː/, `â` /ə̆/, `ư` /ɨ/, `ươ` /ɨə/.
- **Worked examples:** R01 `/ŋaj˨˩ sɨə˧, mot̚˨˩ʔ ŋɨəj˨˩ zɨ˧˩˧ tʰwiən˨˩ ʂoŋ˧˥ ɓen˧ zoŋ˨˩ ʂoŋ˧/`; R12 `/nɨək̚˧˥ və̆n˧˥ʔ len˧, ɲɨŋ˧ xoŋ˧ aj˧ faj˧˩˧ tɕəː˨˩ mot̚˨˩ʔ miŋ˨˩/`; `Sơn Tinh` `/ʂəːn˧ tɨŋ˧/`; `Thủy Tinh` `/tʰwi˧˩˧ tɨŋ˧/`.
- **Regional variation:** northern 6 tones (hỏi ≠ ngã); most central/southern varieties merge hỏi/ngã and have 4–5 tones; some north-central varieties differ (HIST-14/HIST-15). Do not mark regional speech as error.
- **Status:** provisional teaching approximation only; no historical reconstruction; no audio claim; verify tone contours and any full IPA against HIST-16/HIST-14 before publication.

## Appendix C — File inventory, hashes, and how to rebuild

All paths are in the task workspace `/home/user/.hermes/kanban/workspaces/t_086a4b5c/`.

| File | Role | SHA-256 (at package build) |
|---|---|---|
| `implementation-dossier.md` | This dossier | — (not self-hashed) |
| `mythic-corpus-reconciled.json` | Canonical corpus v2.0 (schema §3.2) | `af235b2301c1b402a832764fd34c7069100332e4e5b8a166f9d4f537df17fc3b` |
| `glossary-reconciled.json` | 68-entry reconciled glossary | `aabbc9a058cf804c8d8a7eb73059a0feba877917a8ea2ef9a89e24a191feb757` |
| `lexicon.json` | 90 lexemes + 26 compounds (SV tags, Hán chars, notes) | `0fe5fd315a7f56974f3712ece17f641f260a5204eefdf84b8707a94caef193f1` |
| `gloss-segments.tsv` | Token→lexeme gloss rows (157 tokens; 130 words + 27 punctuation) | `56a9a77af985359c12bd060bd2e2780b79524475330b360ba54d72898ad0c0ed` |
| `provenance-table.csv` | Segment→motif→sources→rights | `610a475feaadf82d97a1112319038cf2a6263ea6d8a2910cae48c7ced784de5e` |
| `sources.json` | Machine-readable LEG/HIST source register | `cce03cc2651e1b4c97c1f3095a91b922ee8b153a7db0b74e8bee87b0b6ef9dd7` |
| `verify_package.py` | Validation gate (691 checks) | — |
| `dossier-checks.txt` | Last verification log | — |
| `build_package.py` | Rebuilds all data outputs from upstream + `sources.json` | — |
| `mythic-corpus.json` | Upstream corpus (kept unchanged) | `9054d384782534d4d3300f7e83ba3af697ee43bef9d15a3edfbe591e8f8e6c90` |
| `vietnamese-mythic-retelling.md` | Upstream retelling (kept unchanged) | `205d468102921ab80b256b5f3943263720cd205e3c518053f35d38dba1ae12bf` |
| `pod-research-memo.md` | Upstream POD memo (kept unchanged) | `41aeb06480e5418ef85ea261272bf9019e1603385cb927e94f424132cad34960` |
| `workshop-brief.md` | Superseded draft (kept unchanged, not authoritative) | `590f1613dc13361cb0bc9f7e5a7f793a4a6bf6f5b29f26bcd6b06b44782244d6` |

**Rebuild and verify.**

```
cd /home/user/.hermes/kanban/workspaces/t_086a4b5c
python3 build_package.py
python3 verify_package.py
```

`build_package.py` regenerates the five data outputs deterministically from `mythic-corpus.json`, `vietnamese-mythic-retelling.md` (glossary parsing), and `sources.json`; upstream files are read-only. `verify_package.py` exits non-zero on any failure; the last run (2026-12-27) reported **691 checks, 0 failures**. Hashes above will change only if the data outputs or upstream files change.

## Appendix D — Sign-off checklist for the implementation worker

- [ ] Load `mythic-corpus-reconciled.json` as the only corpus source; ignore `workshop-brief.md`.
- [ ] Render the frame labels and story-layer labels from §2.2 exactly; verify none of the §1.5 forbidden phrases appear.
- [ ] Render Vietnamese with full diacritics, NFC search, `lang="vi"`, and preserved punctuation; test NFD input and narrow screens.
- [ ] Render English free translation separately from the optional gloss row; do not auto-align.
- [ ] If showing glosses: use `gloss-segments.tsv` + `lexicon.json`; show compound-span glosses where present; flag unknown tokens.
- [ ] If showing the derived demo row: label it as a fictional workshop device; key identity by lexeme ID (`bà` = `and-01`), never by surface string; keep anchors passing.
- [ ] If showing pronunciation: use the provisional label; do not claim IPA or audio is verified; no fabricated recordings.
- [ ] Show provenance links only from the user-facing source set (exclude LEG-7, LEG-8, HIST-18); show evidence grades honestly if displayed.
- [ ] Do not show Nôm characters unless a curated expert-reviewed list is supplied (none at launch).
- [ ] Run `verify_package.py`; record 0 failures before delivery.
