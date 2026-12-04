"""Make a slim copy of a recorded world. The world itself is not changed.

    python scripts/slim_world.py code/terralingua/logs_dev/logs/villages_1 /somewhere/villages_1

Worlds recorded before 2026-12-04 saved every link path of every memory on
every turn. The copy keeps what code/hou_memory/audit_log.py keeps, which is
all any tool reads, and is about a fifth of the size. Every other file is
copied as it is.
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code/hou_memory"))
from audit_log import slim  # noqa: E402


def slim_world(src: Path, dest: Path) -> tuple[int, int]:
    """Bytes of audit files before and after."""
    if dest.exists():
        raise SystemExit(f"{dest} is already there")
    before = after = 0
    for path in sorted(p for p in src.rglob("*") if p.is_file()):
        out = dest / path.relative_to(src)
        out.parent.mkdir(parents=True, exist_ok=True)
        if not path.name.endswith("_memory_audit.jsonl"):
            shutil.copy2(path, out)
            continue
        before += path.stat().st_size
        dump = path.with_name(path.name.replace("_memory_audit.jsonl", "_hou_memory.json"))
        texts = {m["memory_id"]: m["text"] for m in json.loads(dump.read_text(encoding="utf-8")).get("memories", [])} if dump.exists() else {}
        with open(path, encoding="utf-8") as lines, open(out, "w", encoding="utf-8") as saved:
            for line in lines:
                if not line.strip():
                    saved.write(line)
                    continue
                event = json.loads(line)
                same = {r["id"] for r in event.get("rows", []) if texts.get(r["id"]) == r.get("text")}
                saved.write(json.dumps(slim(event, same), allow_nan=False) + "\n")
        after += out.stat().st_size
    return before, after


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    before, after = slim_world(Path(sys.argv[1]), Path(sys.argv[2]))
    print(f"{Path(sys.argv[1]).name}: memory records {before / 1e6:.0f} MB -> {after / 1e6:.0f} MB")
