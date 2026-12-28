# Citation URL liveness check — 2026-12-28

Method: `curl -L -r 0-0` with a desktop User-Agent against every URL in `sources.json` (25 URLs; HIST-4 has none), 25 s timeout, then 60 s retries for failures; DOIs additionally resolved through the Crossref API. Raw first pass: `url-check.tsv`.

This checks that a link answers. It does not re-verify the claims each source supports; that is what the E1–E4 evidence grades in `sources.json` record.

| Result | IDs |
|---|---|
| Answers HTTP 200/206 | HIST-1, 6, 7, 9, 10, 11, 12, 13, 16, 17, 18; LEG-1, 2, 3, 4, 5, 6, 8 |
| Publisher returns HTTP 403 to a script; DOI exists in Crossref with the registered title | HIST-2 (Dutton 2005), HIST-5, HIST-8, HIST-14, HIST-15 — all paywalled, as the register already says |
| Publisher returned HTTP 503; DOI exists in Crossref | HIST-3 (Thompson 2010), already noted in the register |
| **Does not resolve** (DNS failure, curl exit 6) | **LEG-7** `mytourguide.com.vn` — this is a user-facing exclusion and an orientation-only lead, so no displayed citation breaks |

Notes:
- LEG-1, LEG-2, LEG-3 and HIST-6 timed out at 25 s on the first pass and returned 200 on retry (LEG-2 took 28 s). Treat the Hanoi National University of Education pages as slow.
- LEG-2 and LEG-3 are E3 (search-excerpt) sources in the register; the page answering does not upgrade that grade.
- HIST-4 (Woodside 1971) is a book with no URL. It is cited only as a secondary reference via HIST-3.
