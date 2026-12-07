"""Share grades through git: one small packed file for each grader and set.

    make share-grades NAME=andre     pack your grades into shared_grading/
    make grades                      load everyone's grades from shared_grading/

A packed file is named <name>_<set>_<DDMM>.tar.gz, with the day of the last
grade in it, and holds that set's pairs_<name>.csv and ratings_<name>.csv.
Loading never replaces a grade file on this machine that has more rows.
"""
import argparse
import csv
import io
import re
import tarfile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SETS = ROOT / "output" / "analysis" / "rescued"
SHARED = ROOT / "shared_grading"
GRADES = re.compile(r"^(?:\./)?(\w+)/((?:pairs|ratings)_(\w+)\.csv)$")


def rows(text: str) -> list[dict]:
    return list(csv.DictReader(io.StringIO(text)))


def short(set_name: str) -> str:
    return set_name.replace("_", "")


def pack(name: str, sets: Path = SETS, shared: Path = SHARED) -> list[Path]:
    """One packed file for each set the grader has grades in. An older one of theirs for that set is replaced."""
    made = []
    for folder in sorted(p for p in sets.iterdir() if p.is_dir()):
        files = [f for f in (folder / f"pairs_{name}.csv", folder / f"ratings_{name}.csv") if f.exists()]
        stamps = [float(r["saved_at"]) for f in files for r in rows(f.read_text()) if r.get("saved_at")]
        if not stamps:
            continue
        shared.mkdir(exist_ok=True)
        for old in shared.glob(f"{name}_{short(folder.name)}_*.tar.gz"):
            old.unlink()
        out = shared / f"{name}_{short(folder.name)}_{datetime.fromtimestamp(max(stamps)):%d%m}.tar.gz"
        with tarfile.open(out, "w:gz") as tar:
            for f in files:
                tar.add(f, arcname=f"{folder.name}/{f.name}")
        made.append(out)
    return made


def unpack(sets: Path = SETS, shared: Path = SHARED) -> list[str]:
    """Take the grade files out of every packed file. Only grade files are read, and only into a set that is here."""
    lines = []
    for packed in sorted(shared.glob("*.tar.gz")):
        with tarfile.open(packed) as tar:
            for member in tar.getmembers():
                found = GRADES.match(member.name)
                if not (found and member.isfile() and (sets / found.group(1)).is_dir()):
                    continue
                text = tar.extractfile(member).read().decode()
                here = sets / found.group(1) / found.group(2)
                have = len(rows(here.read_text())) if here.exists() else -1
                if len(rows(text)) > have:
                    here.write_text(text)
                    lines.append(f"{found.group(1)}/{found.group(2)}: {len(rows(text))} grades from {packed.name}")
                elif len(rows(text)) < have:
                    lines.append(f"{found.group(1)}/{found.group(2)}: kept yours, it has {have} grades and {packed.name} has {len(rows(text))}")
    return lines


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pack", metavar="NAME", help="pack this grader's grades into shared_grading/")
    args = parser.parse_args()
    if args.pack:
        made = pack(args.pack)
        print("\n".join(f"Packed {p.relative_to(ROOT)}. Commit and push it." for p in made) or f"No grades by {args.pack} here.")
    else:
        print("\n".join(unpack()) or "Nothing new in shared_grading/.")
