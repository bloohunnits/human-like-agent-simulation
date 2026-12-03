"""How a recorded world did, read from its logs. No sim and no model.

    make report RUNS="returning_2 villages_1"

Two numbers say whether a world can test linked memory:
  busy     turns in 100 that are a gift, a theft, a note or a child request
           and not a step. Under 5 the world is quiet and its cards are not
           graded (judging.BUSY).
  returns  times a being sees someone again after more than AWAY turns apart.
           That is when an old memory of them can matter.
"""
import argparse
import json
from collections import Counter
from pathlib import Path

from rescued_cards import agent_steps, as_tick, load_json, load_jsonl

LOGS = Path(__file__).resolve().parents[1] / "code/terralingua/logs_dev/logs"
AWAY = 20
PRICE = {"gpt-5-mini": (0.25, 2.00)}  # dollars per million tokens in and out


def people(record: dict) -> set[str]:
    out = set()
    for source in record.get("sources", []):
        kind, _, key = source.partition(":")
        if kind == "entity" and json.loads(key)[0] == "person":
            out.add(json.loads(key)[1])
    return out


def report(run_dir: Path) -> dict:
    logs = run_dir / "agent_logs"
    deeds, returns, turns, last = Counter(), 0, 0, 0
    tags = sorted(p.name[:-len("_memory_audit.jsonl")] for p in logs.glob("*_memory_audit.jsonl"))
    for tag in tags:
        deeds.update((s.get("action") or {}).get("action") for s in agent_steps(logs, tag).values())
        seen = {}
        for rec in load_jsonl(logs / f"{tag}_memory_audit.jsonl"):
            tick = as_tick(rec["tick"])
            turns, last = turns + 1, max(last, tick)
            for who in people(rec):
                returns += who in seen and tick - seen[who] > AWAY
                seen[who] = tick
    tokens_in = tokens_out = 0
    costs = run_dir / "costs.csv"
    for line in costs.read_text(encoding="utf-8").splitlines()[1:] if costs.exists() else []:
        _, _, a, b = line.split(",")[:4]
        tokens_in, tokens_out = tokens_in + int(a), tokens_out + int(b)
    model = load_json(run_dir / "memory_config.json", {}).get("actor_model")
    price = PRICE.get(model)
    return {"world": run_dir.name, "turns": last + 1, "beings": len(tags), "being_turns": turns,
            "busy": round(100 * (1 - deeds["move"] / max(1, sum(deeds.values()))), 1), "returns": returns,
            "cost": round((tokens_in * price[0] + tokens_out * price[1]) / 1e6, 2) if price and tokens_in else None}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("runs", nargs="+", help="world names under code/terralingua/logs_dev/logs, or folders")
    rows = [report(Path(r) if Path(r).is_dir() else LOGS / r) for r in parser.parse_args().runs]
    print(f"{'world':<20}{'turns':>6}{'beings':>8}{'busy':>7}{'returns':>9}{'cost':>8}")
    for r in rows:
        cost = f"${r['cost']:.2f}" if r["cost"] is not None else "?"
        print(f"{r['world']:<20}{r['turns']:>6}{r['beings']:>8}{r['busy']:>7}{r['returns']:>9}{cost:>8}")
    print(f"\nbusy: turns in 100 that are not a step. 5 or more is busy enough to grade.\n"
          f"returns: times a being sees someone again after more than {AWAY} turns apart.")
