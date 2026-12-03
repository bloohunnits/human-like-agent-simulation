"""A recorded world in a form a person can read, from its logs alone. No sim
and no model.

    make report RUNS="returning_2 villages_1"      the numbers, in the terminal
    make grade, then http://127.0.0.1:5057/world   the page

Two numbers say whether a world can test linked memory:
  busy     turns in 100 that are a gift, a theft, a note or a child request
           and not a step. Under 5 the world is too quiet to grade (judging.BUSY).
  returns  times a being sees someone again after more than AWAY turns apart.
           That is when an old memory of them can matter.
"""
import argparse
import ast
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import judging

LOGS = judging.ROOT / "code/terralingua/logs_dev/logs"
AWAY = 20      # turns apart before seeing someone again counts as a return
SPAN = 20      # turns per row of the table
HUNGRY = 20    # the energy under which the world tells a being it is weak from hunger
PRICE = {"gpt-5-mini": (0.25, 2.00)}  # dollars per million tokens in and out
KINDS = {"give": "gift", "take": "take", "spawn": "child", "reproduce": "child"}
_cache = {}


def _json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def _steps(logs: Path) -> dict[str, dict[int, dict]]:
    """tag -> turn -> what that being saw and did. After a resume the later line wins."""
    out = {}
    for path in sorted(logs.glob("being*.jsonl")):
        if not re.fullmatch(r"being[\d_]+", path.stem):
            continue
        rows = {}
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                rec = json.loads(line)
                rows[int(float(rec["timestamp"]))] = rec
            except (ValueError, KeyError):
                continue  # a run in progress may have a partial last line
        if rows:
            out[path.stem] = rows
    return out


def _literal(text, default):
    """The logs store dicts and lists as their Python text."""
    try:
        return ast.literal_eval(text) if isinstance(text, str) and text else text or default
    except (ValueError, SyntaxError):
        return default


def _in_view(rec: dict) -> list[tuple[str, int]]:
    """Each thing in sight and how many steps away it is. Both engines store the same map."""
    out = []
    seen = _literal((rec.get("observation") or {}).get("observation"), {})
    for spot, things in seen.items() if isinstance(seen, dict) else []:
        if m := re.fullmatch(r"\((-?\d+), (-?\d+)\)", str(spot)):
            out += [(str(thing), abs(int(m.group(1))) + abs(int(m.group(2)))) for thing in things]
    return out


def _cost(run_dir: Path):
    tokens_in = tokens_out = 0
    for line in (_json_lines(run_dir / "costs.csv"))[1:]:
        parts = line.split(",")
        tokens_in, tokens_out = tokens_in + int(parts[2]), tokens_out + int(parts[3])
    price = PRICE.get(_json(run_dir / "memory_config.json", {}).get("actor_model"))
    return round((tokens_in * price[0] + tokens_out * price[1]) / 1e6, 2) if price and tokens_in else None


def _json_lines(path: Path) -> list[str]:
    try:
        return path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return []


def read(run_dir: Path) -> dict:
    """Headline numbers, a row per SPAN turns, every deed that was not a step,
    and each being's life."""
    logs = run_dir / "agent_logs"
    stamp = max((p.stat().st_mtime for p in logs.glob("being*.jsonl")), default=0)
    if _cache.get(run_dir, (None,))[0] == stamp:
        return _cache[run_dir][1]
    steps, names, lives = _steps(logs), _json(run_dir / "agent_names.json", {}), _json(run_dir / "agent_events.json", {})
    names = {tag: names.get(tag) or next(iter(rows.values())).get("agent") or tag for tag, rows in steps.items()}
    people = set(names.values())
    deeds, spans, feed, beings, returns, last = Counter(), defaultdict(Counter), [], [], 0, 0
    askers = defaultdict(set)  # child name -> the beings who asked for that child
    for tag, rows in steps.items():
        for rec in rows.values():
            act = rec.get("action") or {}
            if act.get("action") == "spawn" and (act.get("params") or {}).get("name"):
                askers[act["params"]["name"]].add(names[tag])
    for tag, rows in steps.items():
        who, seen, mine = names[tag], {}, Counter()
        for tick in sorted(rows):
            rec = rows[tick]
            act = rec.get("action") or {}
            kind = act.get("action")
            deeds[kind] += 1
            last = max(last, tick)
            span = spans[tick // SPAN]
            span["turns"] += 1
            span["hungry"] += float((rec.get("observation") or {}).get("energy") or 0) < HUNGRY
            for other in {name for name, _ in _in_view(rec) if name in people}:
                if other in seen and tick - seen[other] > AWAY:
                    returns, span["return"] = returns + 1, span["return"] + 1
                    feed.append({"turn": tick, "kind": "return", "who": who, "tag": tag,
                                 "text": f"{who} sees {other} again after {tick - seen[other]} turns."})
                seen[other] = tick
            if kind and kind != "move":
                group = KINDS.get(kind, "note" if "artifact" in kind else "other")
                span[group], mine[group] = span[group] + 1, mine[group] + 1
                feed.append({"turn": tick, "kind": group, "who": who, "tag": tag,
                             "text": judging._deed(kind, act.get("params"), who)})
        life = lives.get(tag) or {}
        parents = sorted(askers.get(who) or {names.get(t, t) for t, e in lives.items() if any(c.get("child_tag") == tag for c in e.get("spawn") or [])})
        born, died = life.get("spawn_time", min(rows)), life.get("death_time")
        if born and parents:
            spans[born // SPAN]["born"] += 1
            feed.append({"turn": born, "kind": "born", "who": who, "tag": tag, "text": f"{who} is born to {judging._names(parents)}."})
        if died is not None:
            spans[died // SPAN]["died"] += 1
            feed.append({"turn": died, "kind": "died", "who": who, "tag": tag, "text": f"{who} dies of {life.get('death_reason') or 'unknown causes'}."})
        beings.append({"tag": tag, "name": who, "born": born, "parents": parents, "died": died, "why": life.get("death_reason"),
                       "turns": len(rows), "gift": mine["gift"], "take": mine["take"], "child": mine["child"], "note": mine["note"]})
    table = []
    for i in sorted(spans):
        s, n = spans[i], max(1, spans[i]["turns"])
        acted = s["gift"] + s["take"] + s["note"] + s["child"] + s["other"]
        table.append({"from": i * SPAN, "to": min(last, i * SPAN + SPAN - 1), "beings": round(n / (min(last, i * SPAN + SPAN - 1) - i * SPAN + 1), 1),
                      "hungry": round(100 * s["hungry"] / n), "busy": round(100 * acted / n, 1),
                      **{k: s[k] for k in ("gift", "take", "note", "child", "born", "died", "return")}})
    feed.sort(key=lambda e: (e["turn"], e["who"]))
    out = {"world": run_dir.name, "turns": last + 1 if steps else 0, "beings_n": len(steps), "being_turns": sum(deeds.values()),
           "busy": round(100 * (1 - deeds["move"] / max(1, sum(deeds.values()))), 1), "busy_bar": judging.BUSY,
           "returns": returns, "away": AWAY, "cost": _cost(run_dir), "table": table, "feed": feed,
           "beings": sorted(beings, key=lambda b: (b["born"], b["name"]))}
    _cache[run_dir] = (stamp, out)
    return out


def turn(run_dir: Path, tag: str, tick: int) -> dict:
    """One being on one turn: what it had, saw and heard, what came to mind, what it did."""
    logs = run_dir / "agent_logs"
    rec = _steps(logs).get(tag, {}).get(tick)
    if rec is None:
        raise ValueError("That being took no turn then.")
    who, obs, act = rec.get("agent") or tag, rec.get("observation") or {}, rec.get("action") or {}
    saw, food = [], []
    for name, away in sorted(_in_view(rec), key=lambda x: x[1]):
        try:
            food.append((away, float(name)))
        except ValueError:
            saw.append(f"{name} is {away} step{'' if away == 1 else 's'} away.")
    if food:
        near = min(food)[0]
        saw.append(f"{len(food)} piece{'' if len(food) == 1 else 's'} of food in sight, the nearest {near} step{'' if near == 1 else 's'} away.")
    heard = _literal(obs.get("incoming_broadcasts") or obs.get("message"), {})
    heard = [f'{k}: "{str(v).strip()}"' for k, v in heard.items()] if isinstance(heard, dict) else [str(heard)]
    mind = []
    created = {m.get("memory_id"): m.get("t_created") for m in _json(logs / f"{tag}_hou_memory.json", {}).get("memories", [])}
    for line in _json_lines(logs / f"{tag}_memory_audit.jsonl"):
        if f'"tick": {tick},' not in line[:400]:
            continue
        audit = json.loads(line)
        rows, solo, picked = {r["id"]: r for r in audit.get("rows", [])}, set(audit.get("solo_selected", [])), audit.get("selected", [])
        for mem_id in picked + [i for i in audit.get("solo_selected", []) if i not in picked]:
            age = tick - created[mem_id] if created.get(mem_id) is not None else None
            mind.append({"lines": judging._turn(rows.get(mem_id, {}).get("text", ""), who), "ago": age,
                         "how": "pushed out by a linked memory" if mem_id not in picked else "came to mind" if mem_id in solo else "came to mind through a link"})
    energy = str(obs.get("energy") or "").removesuffix(".0")
    return {"who": who, "turn": tick, "energy": energy, "saw": saw, "heard": heard,
            "mind": mind, "did": judging._deed(act.get("action") or "nothing", act.get("params"), who), "said": act.get("message") or "",
            "plan": rec.get("internal_memory") or ""}


def worlds() -> list[str]:
    """Recorded worlds, newest first."""
    found = [p.parent for p in LOGS.glob("*/agent_logs") if any(p.glob("being*.jsonl"))]
    return [p.name for p in sorted(found, key=lambda p: -p.stat().st_mtime)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="How recorded worlds did: busy enough to grade, how many returns, what they cost.")
    parser.add_argument("runs", nargs="+", help="world names under code/terralingua/logs_dev/logs, or folders")
    print(f"{'world':<20}{'turns':>6}{'beings':>8}{'busy':>7}{'returns':>9}{'cost':>8}")
    for name in parser.parse_args().runs:
        r = read(Path(name) if Path(name).is_dir() else LOGS / name)
        cost = f"${r['cost']:.2f}" if r["cost"] is not None else "?"
        print(f"{r['world']:<20}{r['turns']:>6}{r['beings_n']:>8}{r['busy']:>7}{r['returns']:>9}{cost:>8}")
    print(f"\nbusy: turns in 100 that are not a step. {judging.BUSY} or more is busy enough to grade.\n"
          f"returns: times a being sees someone again after more than {AWAY} turns apart.\n"
          f"To read what happened: make grade, then open http://127.0.0.1:5057/world")
