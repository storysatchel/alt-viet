#!/usr/bin/env python3
"""Extract the comparative table of Ferlus (2014) "Proto viet-muong (Proto-Vietic)".

Input is the text of the HAL preprint halshs-02490370 produced by

    pdftotext -layout halshs-02490370.pdf out.txt

Output is data/pvm/ferlus2014_pong_table.tsv, one row per table line that has the
full column set. Cells are copied verbatim (no normalisation of diacritics, tone
digits, '>' markers, '(t!)' / '(v!)' flags, '-' or 'o' placeholders). The table's
first column is headed "Pong C" (Pong commun), i.e. it is the author's Common Pong
headword, not a form the author labels PVM; the stage column says so.

Lines that do not split into the eight expected cells are not guessed at: they are
counted and listed with --report so a person can check them against the PDF.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "pvm" / "ferlus2014_pong_table.tsv"

HEADER = re.compile(r"^\s*Pong C\s+Viet\s+Pong\s+Phong\s+Toum\s+Liha\s+N°\s+sens\s*$")
NUMBER = re.compile(r"^(?:\d+(?:\.\d+)?[a-z]?(?:/\d+(?:\.\d+)?[a-z]?)?|\*\*\*)$")
CELL_SPLIT = re.compile(r"\s{2,}")
COLUMNS = ["pong_c", "viet", "pong", "phong", "toum", "liha", "ferlus_no", "sens_fr"]
FIELDS = ["row_id", "section_line", "extra_senses"] + COLUMNS + ["pdf_page"]


def split_cells(line):
    return CELL_SPLIT.split(line.strip())


def parse(text):
    rows, skipped = [], []
    section = ""
    in_table = False
    for page_no, page in enumerate(text.split("\f"), start=1):
        first_on_page = True
        for raw in page.splitlines():
            if not raw.strip():
                continue
            is_first, first_on_page = first_on_page, False
            if is_first and re.fullmatch(r"\d{1,3}", raw.strip()):
                continue  # printed page number at the top of the page
            if HEADER.match(raw):
                in_table = True
                continue
            if not in_table:
                continue
            cells = split_cells(raw)
            if len(cells) == 8 and NUMBER.match(cells[6]):
                rows.append(
                    {
                        "section_line": section,
                        "extra_senses": "",
                        **dict(zip(COLUMNS, cells)),
                        "pdf_page": page_no,
                    }
                )
            elif len(cells) == 2 and NUMBER.match(cells[0]) and rows:
                extra = rows[-1]["extra_senses"]
                rows[-1]["extra_senses"] = (extra + " | " if extra else "") + cells[0] + ":" + cells[1]
            elif len(cells) == 1 and NUMBER.match(cells[0]) and rows:
                extra = rows[-1]["extra_senses"]
                rows[-1]["extra_senses"] = (extra + " | " if extra else "") + cells[0] + ":"
            elif len(cells) >= 4 and not any(NUMBER.match(c) for c in cells):
                section = " ".join(cells)
            elif re.fullmatch(r"\d{1,3}", raw.strip()):
                continue  # printed page number
            else:
                skipped.append((page_no, raw.rstrip()))
    for i, row in enumerate(rows, start=1):
        row["row_id"] = f"F14-T{i:04d}"
    return rows, skipped


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("text", help="pdftotext -layout output of halshs-02490370.pdf")
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--report", action="store_true", help="list skipped lines")
    args = ap.parse_args(argv)
    rows, skipped = parse(Path(args.text).read_text(encoding="utf-8"))
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} rows written to {out}; {len(skipped)} lines not parsed", file=sys.stderr)
    if args.report:
        for page_no, line in skipped:
            print(f"pdf p.{page_no}: {line}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
