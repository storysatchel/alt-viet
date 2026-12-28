"""Shared helpers for the workshop tests: run Audition on a temporary copy of src/."""
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
AU = os.environ.get("AU", "au")


def au_run(args, files):
    """Run `au` in a temp dir holding lexicon.csv, morphology.yaml and `files`
    ({name: text}); return the temp dir's output files as {name: text}."""
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        for name in ("lexicon.csv", "morphology.yaml"):
            shutil.copy(SRC / name, work / name)
        for name, text in files.items():
            (work / name).write_text(text, encoding="utf-8")
        proc = subprocess.run([AU, *args], cwd=work, capture_output=True, text=True)
        if proc.returncode != 0:
            raise AssertionError(f"au {' '.join(args)} failed:\n{proc.stdout}\n{proc.stderr}")
        return {p.name: p.read_text(encoding="utf-8") for p in work.iterdir()}


def translate(target, lines):
    """Translate each gloss line (without the __ __ markers) to a single target; plain text."""
    src = "".join(f"__{line}__\n" for line in lines)
    out = au_run(["--targets", target], {"t.md.au": src})["t.md"]
    lines_out = out.rstrip("\n").split("\n")
    assert all(l.startswith("__") and l.endswith("__") for l in lines_out), lines_out
    return [l[2:-2] for l in lines_out]


def lexicon_ids(pvm=False):
    """Ids in src/lexicon.csv. By default only the workshop's own lexemes, which have a
    `translation`; the Proto-Viet-Muong rows (ids starting `pvm_`) have only a `pvm` form."""
    import csv

    with open(SRC / "lexicon.csv", encoding="utf-8", newline="") as f:
        ids = [row["id"] for row in csv.DictReader(f)]
    return [i for i in ids if i.startswith("pvm_") == pvm]


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)
