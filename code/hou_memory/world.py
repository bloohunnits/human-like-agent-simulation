"""A recorded world in a form a person can read, from its logs alone. No sim
and no model.

    make report RUNS="returning_2 villages_1"      the numbers, in the terminal
    make grade, then http://127.0.0.1:5057/world   the page

Two numbers say whether a world can test linked memory:
  busy     turns in 100 that are a gift, a theft, a note or a child request
           and not a step. Under 5 the world is too quiet to grade (judging.BUSY).
  returns  times a being sees someone again after more than AWAY turns apart.
           That is when an old memory of them can matter. Counted too: how many
           of them are between beings with a past (a gift, a theft or a child
           request before they parted), and how many while the being is hungry.

These numbers are fair to pick worlds on. They count chances for an old memory
to matter. They never look at what a formula picked or at a grade.
"""
import argparse
import ast
import json
import os
import re
import textwrap
from collections import Counter, defaultdict
from pathlib import Path

import judging
from audit_log import with_text

LOGS = judging.ROOT / "code/terralingua/logs_dev/logs"
AWAY = 20      # turns apart before seeing someone again counts as a return
SPAN = 20      # turns per row of the table
HUNGRY = 20    # the energy under which the world tells a being it is weak from hunger
# Dollars per million tokens in and out. A model that is not listed has no cost, so a cost cap cannot stop it.
# gpt-5-mini was shut down by OpenAI in December 2026. Its price stays so older worlds still show their cost.
PRICE = {"gpt-5-mini": (0.25, 2.00), "gpt-6-luna": (0.10, 0.50), "gpt-6.1-terra": (1.00, 5.00), "gpt-6.2-sol": (2.00, 10.00)}
GAPS = ((40, "21 to 40"), (80, "41 to 80"), (10 ** 9, "over 80"))  # turns apart, for the count of returns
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
        return {**_cache[run_dir][1], "story": saved_story(run_dir)}
    steps, names, lives = _steps(logs), _json(run_dir / "agent_names.json", {}), _json(run_dir / "agent_events.json", {})
    names = {tag: names.get(tag) or next(iter(rows.values())).get("agent") or tag for tag, rows in steps.items()}
    people = set(names.values())
    deeds, spans, feed, beings, returns, last = Counter(), defaultdict(Counter), [], [], 0, 0
    gaps, with_past, in_need = Counter(), 0, 0
    askers = defaultdict(set)  # child name -> the beings who asked for that child
    deals = defaultdict(list)  # the two beings -> (turn, what one did to the other), for "they have a past"
    for tag, rows in steps.items():
        for tick, rec in rows.items():
            act = rec.get("action") or {}
            params = act.get("params") or {}
            if act.get("action") == "spawn" and params.get("name"):
                askers[params["name"]].add(names[tag])
            if act.get("action") in ("give", "take", "spawn") and (other := params.get("target") or params.get("partner")) in people:
                deals[frozenset((names[tag], other))].append((tick, judging._deed(act["action"], params, names[tag])))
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
            hungry = float((rec.get("observation") or {}).get("energy") or 0) < HUNGRY
            span["hungry"] += hungry
            for other in {name for name, _ in _in_view(rec) if name in people}:
                if other in seen and tick - seen[other] > AWAY:
                    returns, span["return"] = returns + 1, span["return"] + 1
                    gaps[next(label for most, label in GAPS if tick - seen[other] <= most)] += 1
                    past = [d for d in deals[frozenset((who, other))] if d[0] <= seen[other]]  # before they parted
                    with_past, in_need = with_past + bool(past), in_need + hungry
                    feed.append({"turn": tick, "kind": "return", "who": who, "tag": tag, "past": bool(past),
                                 "text": f"{who} sees {other} again after {tick - seen[other]} turns."
                                         + (f" Before they parted, on turn {max(past)[0]}: {max(past)[1]}" if past else " They have no past.")})
                seen[other] = tick
            if kind and kind != "move":
                group = KINDS.get(kind, "note" if "artifact" in kind else "other")
                span[group], mine[group] = span[group] + 1, mine[group] + 1
                feed.append({"turn": tick, "kind": group, "who": who, "tag": tag,
                             "text": judging._deed(kind, act.get("params"), who), "said": (act.get("message") or "").strip()})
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
           "returns": returns, "away": AWAY, "with_past": with_past, "in_need": in_need, "gaps": [{"apart": label, "n": gaps[label]} for _, label in GAPS],
           "cost": _cost(run_dir), "table": table, "feed": feed,
           "beings": sorted(beings, key=lambda b: (b["born"], b["name"]))}
    _cache[run_dir] = (stamp, out)
    return {**out, "story": saved_story(run_dir)}  # the story is read fresh, it can be written after the facts are cached


STORY_ASK = """You are reading the log of a small survival world. Beings walk a grid, eat food to stay alive, talk, give energy,
take energy, leave notes and have children. The team that ran it studies memory: whether an old memory of someone comes
back when that someone returns. Two numbers matter to them. Busy is how many turns in 100 were not a step, and under
{bar} the world is too quiet to use. Returns is how many times a being saw someone again after more than {away} turns apart.

Write for a teammate who has not read the log. Use short plain sentences and the beings' names. Say only what the log shows.
Reply as json with these keys:
"story": 5 to 8 sentences on what happened, in order.
"why": 2 or 3 sentences on why the world was busy or quiet and why it had many or few returns. Use the numbers.
"try_next": one sentence naming the one setting you would change to get a world that is busy and has many returns.
"moments": up to 5 turns worth opening, each {{"turn": number, "who": name, "why": one sentence}}. Prefer returns where an old memory of the other being should matter."""


def story_input(facts: dict, most: int = 500) -> str:
    """The facts as text for the model: the numbers, the table, the beings, then the lines."""
    feed = facts["feed"]
    if len(feed) > most:  # a long world keeps every birth, death and return, and an even share of the rest
        keep = [e for e in feed if e["kind"] in ("born", "died", "return")]
        rest = [e for e in feed if e["kind"] not in ("born", "died", "return")]
        feed = sorted(keep + rest[::max(1, len(rest) // max(1, most - len(keep)))], key=lambda e: (e["turn"], e["who"]))
    lines = [f"World {facts['world']}: {facts['turns']} turns, {facts['beings_n']} beings. Busy {facts['busy']}. Returns {facts['returns']}, "
             f"{facts['with_past']} of them between beings with a past and {facts['in_need']} while the being was hungry.", "",
             "Every 20 turns (turns: beings alive, percent hungry, gifts, takes, notes, child requests, born, died, returns):"]
    lines += [f"{r['from']}-{r['to']}: {r['beings']}, {r['hungry']}%, {r['gift']}, {r['take']}, {r['note']}, {r['child']}, {r['born']}, {r['died']}, {r['return']}"
              for r in facts["table"]]
    lines += ["", "Beings (born, died, turns lived):"]
    lines += [f"{b['name']}: born turn {b['born']}" + (f" to {' and '.join(b['parents'])}" if b["parents"] else "")
              + (f", died turn {b['died']} of {b['why']}" if b["died"] is not None else ", alive at the end") + f", {b['turns']} turns" for b in facts["beings"]]
    lines += ["", "What happened (every turn that was not a step, with what the being said):"]
    lines += [f"Turn {e['turn']}: {e['text']}" + (f' Said: "{e["said"][:200]}"' if e.get("said") else "") for e in feed]
    return "\n".join(lines)


def story(run_dir: Path, model: str | None = None, client=None) -> dict:
    """Ask a model what happened in this world and why. Costs about a cent. Saved next to the logs, so it is asked once."""
    facts = read(run_dir)
    if not facts["being_turns"]:
        raise ValueError("This world has no turns yet.")
    if client is None:
        from openai import OpenAI
        judging._load_env()
        client = OpenAI()
    model = model or os.environ.get("MODEL_NAME") or "gpt-5-mini"
    reply = client.chat.completions.create(
        model=model, response_format={"type": "json_object"},
        messages=[{"role": "system", "content": STORY_ASK.format(bar=judging.BUSY, away=AWAY)}, {"role": "user", "content": story_input(facts)}],
        **({"reasoning_effort": "low"} if model.startswith("gpt-5") and "luna" not in model else {}))
    said = json.loads(reply.choices[0].message.content or "{}")
    tokens = (reply.usage.prompt_tokens, reply.usage.completion_tokens) if reply.usage else (0, 0)
    price = PRICE.get(model)
    out = {"story": str(said.get("story", "")), "why": str(said.get("why", "")), "try_next": str(said.get("try_next", "")),
           "moments": [m for m in said.get("moments", []) if isinstance(m, dict) and "turn" in m][:5],
           "model": model, "turns": facts["turns"], "cost": round((tokens[0] * price[0] + tokens[1] * price[1]) / 1e6, 4) if price else None}
    (run_dir / "story.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    return out


def saved_story(run_dir: Path):
    return _json(run_dir / "story.json", None)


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
    for wall in obs.get("walls") or []:  # sectors worlds only
        steps = wall.get("after", 0)
        saw.append(f"Wall to the {wall.get('side')}, " + (f"{steps} step{'' if steps == 1 else 's'} away." if steps else "right beside them."))
    heard = _literal(obs.get("incoming_broadcasts") or obs.get("message"), {})
    heard = [f'{k}: "{str(v).strip()}"' for k, v in heard.items()] if isinstance(heard, dict) else [str(heard)]
    mind = []
    memories = _json(logs / f"{tag}_hou_memory.json", {}).get("memories", [])
    created = {m.get("memory_id"): m.get("t_created") for m in memories}
    for line in _json_lines(logs / f"{tag}_memory_audit.jsonl"):
        if f'"tick": {tick},' not in line[:400]:
            continue
        audit = with_text(json.loads(line), memories)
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
    parser.add_argument("--story", action="store_true", help="also ask a model what happened and why, about a cent a world")
    args = parser.parse_args()
    dirs = [Path(name) if Path(name).is_dir() else LOGS / name for name in args.runs]
    print(f"{'world':<20}{'turns':>6}{'beings':>8}{'busy':>7}{'returns':>9}{'cost':>8}")
    for run_dir in dirs:
        r = read(run_dir)
        cost = f"${r['cost']:.2f}" if r["cost"] is not None else "?"
        print(f"{r['world']:<20}{r['turns']:>6}{r['beings_n']:>8}{r['busy']:>7}{r['returns']:>9}{cost:>8}")
        print(f"{'':<20}returns with a past: {r['with_past']}, while hungry: {r['in_need']}, by turns apart: "
              + ", ".join(f"{g['apart']}: {g['n']}" for g in r["gaps"]))
    print(f"\nbusy: turns in 100 that are not a step. {judging.BUSY} or more is busy enough to grade.\n"
          f"returns: times a being sees someone again after more than {AWAY} turns apart.\n"
          f"To read what happened: make grade, then open http://127.0.0.1:5057/world")
    for run_dir in dirs if args.story else []:
        try:
            told = story(run_dir)
        except Exception as e:  # no key, no credit, no network: the numbers above still stand
            print(f"\n{run_dir.name}: no summary, the model did not answer ({type(e).__name__}).")
            continue
        print(f"\n{run_dir.name}, as {told['model']} read it" + (f" (${told['cost']:.3f})" if told["cost"] is not None else "") + ":\n")
        print(textwrap.fill(told["story"], 100), "\n\nWhy: " + textwrap.fill(told["why"], 100), "\n\nTry next: " + textwrap.fill(told["try_next"], 100))
        for m in told["moments"]:
            print(textwrap.fill(f"  Turn {m.get('turn')}, {m.get('who')}: {m.get('why')}", 100, subsequent_indent="    "))
