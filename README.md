# Vietnamese alternate-history workshop

A teaching site built with [Audition](https://github.com/benchristel/audition) and
[mdsite](https://github.com/benchristel/mdsite). It reads twelve original sentences in a traditional-legend setting
(*The Boatkeeper's Promise*), glossed word by word, and shows what documented sound changes do to their words
in an invented history where the Trịnh–Nguyễn partition of Vietnam never ends. The history page separates
what is documented from what is invented.

**Status: draft for native-speaker review.** IPA is provisional, no audio is shipped, and no licence has been
chosen yet (CC BY 4.0 is recommended for the new text). See the site's About page.

## Attribution

This repository was generated from the GitHub template
[storysatchel/chakobsa](https://github.com/storysatchel/chakobsa) (a *template*, not a fork, so there is no
shared history). That template is itself a fork of
[benchristel/audition-mdsite-template](https://github.com/benchristel/audition-mdsite-template). What remains of it is
the project layout, the `build` entry point, the page template's structure and the style-sheet skeleton; every page,
the lexicon, the morphology and the tests were replaced. All Chakobsa and *Dune* content, the images credited to the
Petersons, and the ZONOS 3 and Kokoro speech code were removed. None of those template repositories carries a licence
file, so terms of reuse for the retained structure are unstated. The tools are Ben Christel's Audition and mdsite (the
multi-target build is from the [gavmor/audition](https://github.com/gavmor/audition) fork) and the
[Blades](https://www.npmjs.com/package/@sveti/blades) CSS framework.

The corpus, English working translation, lexicon and bibliography come from the research bundle in `data/` and
`research/` (see `research/bundle-README.md`). The traditional motif and names are public domain; the wording is
original to this project.

## Layout

| Path | What |
| --- | --- |
| `data/` | Source of truth: corpus, lexicon, gloss alignment, sources, `ancestral.tsv` (1651 forms), `language_sources.tsv`; `pvm/` (cited Proto-Viet-Muong source corpus) and `pvm_links.tsv` |
| `tools/build_data.py` | Writes the generated Audition sources from `data/` (`--check` verifies them) |
| `tools/pvm_stage.py` | The PVM stage: lexicon rows (`pvm` column) and the PVM page, from `data/pvm/` |
| `src/*.md.au` | Pages. `story`, `interlinear`, `lexicon`, `sources`, `pvm` are generated; the rest are hand-written |
| `src/lexicon.csv` | Generated lexicon: modern spelling plus the `mv` (1651) column |
| `src/morphology.yaml` | Compounding, sound-change rules, IPA rules and the targets that use them |
| `src/assets/` | `style.css`, `workshop.mjs` (word popovers, view toggles, language tags), `glosses.json` |
| `tests/` | `test_workshop.py` (data, corpus fidelity, sound change, IPA), `test_pvm_stage.py` (the PVM stage) and `ui.test.mjs` (built pages, accessibility, page script) |
| `research/` | Dossier and memos from the research phase; the 1792 frame there is superseded for the language layer |

## Build and test

Audition from the `gavmor/audition` branch `feat/literal-columns` is required: it adds rule groups, `normalize`,
multi-hop `post` rules, curly-quote punctuation ([PR #5](https://github.com/gavmor/audition/pull/5)) and verbatim `cell` columns ([PR #6](https://github.com/gavmor/audition/pull/6)). Install
`bun`, `node` 22 or later and `python3`.

```
git clone --branch feat/literal-columns https://github.com/gavmor/audition /tmp/audition
(cd /tmp/audition && bun install)
npm ci                                                            # test dependencies only (jsdom, axe-core)
AU=/tmp/audition/au ./build                                       # generate, compile, write docs/
AU=/tmp/audition/au python3 -m unittest discover -s tests -v      # data, sound change, IPA
node --test tests/ui.test.mjs                                      # built pages, accessibility, page script
./serve                                                           # http://localhost:3000
```

Do not edit generated files (`src/*.md`, the generated `.md.au` pages, `docs/`): change `data/` or `tools/build_data.py`
and rebuild. Links and asset paths are relative, so the site works under a project subpath. GitHub Pages must be
enabled with source "GitHub Actions" for the deploy job to succeed.
