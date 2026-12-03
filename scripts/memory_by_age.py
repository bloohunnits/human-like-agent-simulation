"""How long a memory lasts in a recorded world, by its age in turns. No sim and no model.

    make ages RUNS="newengine_2 villages_1"

own>=cut    it clears the cutoff with no links, so it could still come to mind
links>=cut  it clears the cutoff with links counted
own slot    it wins one of the slots with no links
final slot  it was shown to the being

This is where the bar for a return comes from. After 10 turns a memory wins a
slot on its own less than one time in ten. After 40 it starts to fall under
the cutoff. So a return after more than 20 turns is one the being would not
recall on its own, and one after more than 40 is one it is close to forgetting.
"""
import json, sys
from collections import defaultdict
from pathlib import Path
LOGS = Path(__file__).resolve().parents[1] / "code/terralingua/logs_dev/logs"
B = [(1, 1), (2, 2), (3, 5), (6, 10), (11, 20), (21, 30), (31, 40), (41, 60), (61, 100), (101, 10**6)]
def bucket(a): return next(f"{lo}-{hi}" if hi < 10**6 else f"{lo}+" for lo, hi in B if lo <= a <= hi)
for world in sys.argv[1:]:
    n = defaultdict(lambda: [0, 0, 0, 0, 0]); cutoff = None
    for audit in sorted((LOGS / world / "agent_logs").glob("*_memory_audit.jsonl")):
        tag = audit.name[:-len("_memory_audit.jsonl")]
        made = {m["memory_id"]: m["t_created"] for m in json.loads((audit.parent / f"{tag}_hou_memory.json").read_text(encoding="utf-8")).get("memories", [])}
        for line in audit.open(encoding="utf-8"):
            rec = json.loads(line); cutoff = rec["config"]["threshold"]
            for r in rec["rows"]:
                if r["id"] not in made: continue
                age = int(rec["tick"] - made[r["id"]])
                if age < 1: continue
                c = n[bucket(age)]; c[0] += 1
                c[1] += r["solo_score"] >= cutoff; c[2] += r["score"] >= cutoff
                c[3] += bool(r.get("selected_without_graph")); c[4] += bool(r.get("selected"))
    print(f"\n{world} (cutoff {cutoff})\n{'age':>8}{'rows':>8}{'own>=cut':>10}{'links>=cut':>12}{'own slot':>10}{'final slot':>12}")
    for lo, hi in B:
        k = f"{lo}-{hi}" if hi < 10**6 else f"{lo}+"; c = n[k]
        if c[0]: print(f"{k:>8}{c[0]:>8}{100*c[1]/c[0]:>9.1f}%{100*c[2]/c[0]:>11.1f}%{100*c[3]/c[0]:>9.1f}%{100*c[4]/c[0]:>11.1f}%")
