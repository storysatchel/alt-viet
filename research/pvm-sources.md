# Proto-Viet-Muong sources: overview

Compiled 2026-12-28 (task t_8e3beae9). Data and schema: [`data/pvm/`](../data/pvm/README.md). Every claim below is backed by a verbatim,
located quote in `data/pvm/rules.json`, `lexicon.json` or `conflicts.json`; this page only points to them.

## What was read

| Id | Source | Read | Gives |
| --- | --- | --- | --- |
| FER2014 | Ferlus, *Proto viet-muong (Proto-Vietic)*, ms. 2005/2014, HAL halshs-02490370 | system + table | PVM initials, finals, vowels, syllable types, the ˀ constriction; 921-row Pong/Viet comparative table |
| FER2004 | Ferlus, *The origin of tones in Viet-Muong*, SEALS XI (2004), pp.297-313 | all | Late PVM three-way rhyme contrast, tonogenesis phases, Early→Late PVM tense/lax hypothesis, *tkal, rkoʔ |
| FER1999 | Ferlus, *Les disharmonies tonales en viet-muong*, CLAO 28(1) | most | 19 etyma with paired `PV (nord)` / `PV (sud)` forms; *k-ma, *r-ka, *r-koˀ, *kr-siːp |
| FER1992 | Ferlus, *Histoire abrégée…*, MKS 20:111-125 | all (summary table is an image) | PV initials, spirantisation table, devoicing, implosive chain, cluster changes |
| FER1982 | Ferlus, *Spirantisation des obstruantes médiales…*, CLAO 11(1):83-106 (HAL revision) | all | PVM initials, medial spirantisation, presyllable types h-h / h-b / b-b, implosives |
| HAU1954 | Haudricourt, *The origin of tones in Vietnamese* (2018 translation) | key pages | -h → falling, -ʔ → rising, table of tonal categories |
| SHI2015 | Shimizu, chữ Nôm reconstruction of Ancient Vietnamese initials, NINJAL 9 | §§1-4.3.1 | six PVM forms cited from Ferlus 2007 (secondary) |
| VU2019 | Vu, initial clusters in quốc ngữ documents, JSEALS 12.1 | survey + abstract | who reconstructed */mb/, */ʔb/, */ɓ/; cluster loss dates |
| SID2021 | Sidwell & Alves, *The Vietic languages: a phylogenetic analysis* | intro, Tables 1 and 3 | survey of reconstructions; coda reflexes; Viet-Muong as a subgroup |

Not obtained (listed in `sources.json` as `not-accessed`/`snippet-only`, never used as a datum): Thompson 1976, Nguyễn Văn Tài 2005, Gage 1985,
Diffloth 1989, the Phonetica 2004 article that reports Thurgood 2002. Ferlus 2007 (the MKED Vietic file) was not retrieved.

## What the sources reconstruct

* **Inventory (Ferlus 2014).** Initials `(pʰ) (tʰ) s (kʰ) h / p t c tʃ k ʔ / b d ɟ (dʒ) g / ɓ ɗ ʄ / m n ɲ ŋ / v j / r l`; finals `p t c k / m n ɲ ŋ / s h / w j / r l`;
  vowels `iː uː i u / eː (əː) oː ə / ɛː aː ɔː a`, plus (ia) (ɨa) (ua) only in loans. Structure: monosyllable `CiV(Cf)/(ˀ)`, sesquisyllable `Cp-CiV(Cf)/(ˀ)`. Brackets are the author's.
* **Tonogenesis.** Haudricourt: -ʔ → rising (sắc-nặng), -h → falling (hỏi-ngã), -Ø level; voiced/voiceless initials then split three tones into six.
  Ferlus: Late PVM was toneless with a three-way rhyme contrast -Ø / -ˀ / -h; the six-tone north and four-tone south differ in whether devoicing came after
  or before loss of -h; the origin of -ˀ in sesquisyllables is an Early-PVM tense/lax contrast copied from Han-period Chinese (he calls it a hypothesis).
* **Medial spirantisation and presyllable loss (Ferlus 1982, 1992).** p-b > v, t-d > d, c-ɟ and tʃ-(dʒ) > gi, k-g > g/gh, s > r in the second syllable of a sesquisyllable;
  after the presyllable fell, these spirants became word-initial phonemes. Presyllable type decides high or low tone series.
* **Implosives.** ɓ ɗ ʄ > (ˀm ˀn ˀŋ) > m n nh (high series); later p t > ɓ ɗ, which is why modern b đ are implosive. Ferlus 1982 revises his earlier view of Mường b/d ~ Viet v/d.
* **Finals.** -s > -lʰ > -i/-y; -l > -i/-y; -p -t -c -k > -p -t -ch/-c; -h kept in southern Vietic and lost in Viet-Muong.
* **Clusters.** occ+r > kʰr > kʂ > ʂ; occ+l > tl > ʈ; ml > mɲ > ɲ; bl > z (north). Quốc ngữ evidence (Vu 2019) puts the end of mnh at the 17th and of tl at the 18th century.

## Conflicts recorded (not resolved)

| Id | Topic |
| --- | --- |
| CF-TERMINOLOGY | PVM = Proto-Vietic (Ferlus) vs Viet-Muong as one of five Vietic subgroups (Sidwell & Alves); `PV` means two different things in Ferlus 1992 and 1999 |
| CF-IMPLOSIVE-BILABIAL | */mb/ vs */ʔb/ vs */ɓ/ (Vu 2019's survey; Ferlus 1982 revision lists ɓ ɗ ʄ) |
| CF-TONOGENESIS-MECHANISM | Haudricourt -ʔ/-h; Diffloth creaky voice; Gage counter-examples; Ferlus tense/lax; Thurgood (excerpt only) |
| CF-TONOGENESIS-INDEPENDENCE | single Late-PVM event (Ferlus) vs independent developments in subgroups (Sidwell & Alves) |
| CF-NORTH-SOUTH-VOICING | Ferlus 1999 gives voiceless (north) and voiced (south) proto-forms for 19 etyma and calls it an anomaly |
| CF-SPIRANTISATION-DATE, CF-DEVOICING-DATE | before the confusions vs about the 12th c.; 10th vs 11th c. (all Ferlus) |
| CF-GAO | gạo: Ferlus 1982 (type h-b) vs 1999 *r-koˀ vs 2004 Early PVM rkoʔ |
| CF-GLOTTAL-CONSTRICTION | whether ˀ on nasals/liquids is /ʔ/ (Ferlus 2014 against Sidwell) |
| CF-INVENTORY | w vs v, aspirates, č/tʃ across Ferlus 1982, 1992, 2014 |
| CF-VOWEL-LENGTH-MA | *k-ma (1999) vs k-maː (2014) |
| CF-SPIRANTISATION-ORIGIN | Haudricourt's r- prefix; Thompson's different arguments (both as reported by Ferlus 1982) |

## Limits

* The lexicon is **small** (57 entries: 19 north/south pairs plus a few single forms) because Ferlus's PVM root lexicon (2007 MKED) and Thompson's ~600 forms were not available.
  The 921-row table gives Common Pong headwords with Viet reflexes: useful for comparison, not PVM.
* Page numbers: HAL files for FER1999 and FER2014 carry no printed pagination; locators there are section names or PDF pages.
* No Proto-Viet-Muong sentence exists in any source read, and none is supplied.
