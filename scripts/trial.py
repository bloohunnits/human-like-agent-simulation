"""One short try at a world, stopped as soon as it is clear it will not work.

A full world costs about $2 and most settings fail in the first 40 turns. A
trial starts a world on its own port, so several can run at once, reads its
logs while it runs, and stops it at the first check it fails. Every trial
leaves a record in trials/<name>.json, whether it worked or not.

    PY=code/terralingua/.venv/bin/python
    $PY scripts/trial.py try_exo_1 --idea "parents from different villages" --villages --turns 70 \\
        --need 12:pairs:2 --need 42:with_past:1 --need 42:alive:6 \\
        -- --scenario_options '{"together":8,"apart":22,"mixed_parents":true}'
    $PY scripts/trial.py --feed try_exo_1      what happened, line by line: every gift, theft, child request and return
    $PY scripts/trial.py --note try_exo_1 "what you saw, and what to change next"
    $PY scripts/trial.py --table        every trial so far, also written to docs/REUNION_TRIALS.md

--need TURN:NUMBER:LEAST is checked once, when the world reaches that turn: the
world is stopped unless NUMBER is at least LEAST. The numbers a check can use:
  alive      beings alive now
  busy       turns in 100 that are not a step
  gifts, takes, asks   gifts, thefts and child requests so far
  pairs      pairs of beings where one gave to, took from or asked the other for a child
  returns    times a being saw someone again after more than 20 turns apart
  with_past  returns between two beings who are such a pair. This is the goal
  hungry     in 100 being-turns of the last 20 turns, how many were under 20 energy
  cost       dollars so far

Flags after -- go to the world as they would after FLAGS= in make run.
"""
import argparse
import json
import os
import random
import re
import signal
import socket
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code/hou_memory"))
RECORDS = ROOT / "trials"
TABLE = ROOT / "docs/REUNION_TRIALS.md"
NUMBERS = ("alive", "busy", "gifts", "takes", "asks", "pairs", "returns", "with_past", "hungry", "cost")
STALL = 420  # seconds with no new turn before a trial is stopped


def parse_need(text: str) -> dict:
    m = re.fullmatch(r"(\d+):(\w+):([\d.]+)", text)
    if not m or m.group(2) not in NUMBERS:
        raise argparse.ArgumentTypeError(f"'{text}' is not TURN:NUMBER:LEAST with NUMBER one of {', '.join(NUMBERS)}")
    return {"turn": int(m.group(1)), "number": m.group(2), "least": float(m.group(3)), "text": text}


def failed(needs: list[dict], now: dict, done: set) -> str | None:
    """The first check that is due and not met. A check is made once."""
    for need in needs:
        if need["text"] in done or now["turns"] < need["turn"]:
            continue
        done.add(need["text"])
        if now[need["number"]] < need["least"]:
            return f"at turn {now['turns']}, {need['number']} was {now[need['number']]:g} and the check asked for at least {need['least']:g}"
    return None


def numbers(run_dir: Path) -> dict | None:
    """Where a world stands, from its logs. Works on a world that is still running.
    None until the first turn is written."""
    import world
    facts = world.read(run_dir)
    if not facts["being_turns"]:
        return None
    steps = world._steps(run_dir / "agent_logs")
    last = max((max(rows) for rows in steps.values()), default=0)
    names = {b["tag"]: b["name"] for b in facts["beings"]}
    people, pairs = set(names.values()), set()
    for tag, rows in steps.items():
        for rec in rows.values():
            act = rec.get("action") or {}
            other = (act.get("params") or {}).get("target") or (act.get("params") or {}).get("partner")
            if act.get("action") in ("give", "take", "spawn") and other in people:
                pairs.add(frozenset((names[tag], other)))
    table = facts["table"]
    used = [int(row.split(",")[2]) for row in world._json_lines(run_dir / "costs.csv")[1:] if row.count(",") >= 3]
    return {"silent": len(used) >= 3 and not any(used[-2:]),  # two turns in a row with no tokens: the model stopped answering
            "turns": facts["turns"], "alive": sum(max(rows) >= last - 1 for rows in steps.values()), "busy": facts["busy"],
            "gifts": sum(r["gift"] for r in table), "takes": sum(r["take"] for r in table), "asks": sum(r["child"] for r in table),
            "pairs": len(pairs), "returns": facts["returns"], "with_past": facts["with_past"],
            "hungry": table[-1]["hungry"] if table else 0, "cost": facts["cost"] or 0.0}


def records() -> list[dict]:
    out = []
    for path in sorted(RECORDS.glob("*.json")):
        try:
            out.append(json.loads(path.read_text(encoding="utf-8")))
        except ValueError:
            continue
    return sorted(out, key=lambda r: r.get("started", ""))


def save(rec: dict) -> None:
    RECORDS.mkdir(exist_ok=True)
    tmp = RECORDS / f".{rec['name']}.tmp"
    tmp.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    tmp.replace(RECORDS / f"{rec['name']}.json")


def held(round_: str) -> float:
    """Dollars this round has spent, counting a running trial at its cap."""
    return sum(r["max_cost"] if r["stop"] == "running" else r["now"].get("cost", 0)
               for r in records() if r.get("round") == round_)


def free_port() -> int:
    for _ in range(200):
        port = random.randrange(9100, 9900, 2)
        try:
            for p in (port, port + 1):
                with socket.socket() as s:
                    s.bind(("127.0.0.1", p))
            return port
        except OSError:
            continue
    raise SystemExit("No free port found.")


def stop_group(proc: subprocess.Popen, grace: float = 20) -> None:
    """End the launcher, the proxy and the world. The world can outlive the
    launcher by many seconds and every turn it runs costs money, so wait for
    the whole group and then force it. On a Mac a group whose only member left
    is a launcher that has ended but was not yet collected answers "not
    permitted", which also means nothing is running."""
    for sig in (signal.SIGTERM, signal.SIGKILL):
        deadline = time.time() + grace
        while True:
            proc.poll()  # collect the launcher once it has ended
            try:
                os.killpg(proc.pid, sig if deadline - time.time() > grace - 0.5 else 0)
            except (ProcessLookupError, PermissionError):
                return
            if time.time() > deadline:
                break
            time.sleep(0.5)


def line(now: dict) -> str:
    return (f"turn {now['turns']:>3}  alive {now['alive']:>2}  busy {now['busy']:>5}  gifts {now['gifts']:>3}  takes {now['takes']:>3}  "
            f"asks {now['asks']:>3}  pairs {now['pairs']:>2}  returns {now['returns']:>3}  with a past {now['with_past']:>3}  "
            f"hungry {now['hungry']:>3}  ${now['cost']:.2f}")


def run(args, flags: list[str]) -> int:
    import world
    run_dir = world.LOGS / args.name
    if run_dir.exists() or (RECORDS / f"{args.name}.json").exists():
        raise SystemExit(f"'{args.name}' is taken. Pick a new name, every trial keeps its record.")
    if not args.idea:
        raise SystemExit("Say what this trial tries with --idea, so the record can be read later.")
    spent = held(args.round)
    if spent + args.max_cost > args.budget:
        raise SystemExit(f"Round {args.round} has ${spent:.2f} spent or held of ${args.budget:.2f}, and this trial may cost "
                         f"${args.max_cost:.2f}. Not started. Wait for a running trial to end or ask for a larger budget.")
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    rec = {"name": args.name, "round": args.round, "idea": args.idea, "villages": args.villages, "flags": flags,
           "turns_asked": args.turns, "needs": [n["text"] for n in args.need], "max_cost": args.max_cost,
           "started": datetime.now().isoformat(timespec="seconds"), "ended": None, "commit": commit,
           "stop": "running", "why": "", "checks": [], "now": {}, "note": ""}
    save(rec)
    python = next(p for p in (ROOT / ".venv/bin/python3", ROOT / "code/terralingua/.venv/bin/python") if p.exists())
    command = [str(python), "code/__main__.py", args.name, str(args.turns), *(["villages"] if args.villages else []), *flags]
    env = {**os.environ, "TL_PORT": str(free_port()), "NO_STORY": "1"}
    print(f"Starting {args.name} on port {env['TL_PORT']}: {' '.join(command[2:])}", flush=True)
    proc = subprocess.Popen(command, cwd=ROOT, env=env, start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    done, seen, moved, now = set(), -1, time.time(), {}
    try:
        while True:
            alive = proc.poll() is None
            now = numbers(run_dir) or now
            if now:
                if now["turns"] > seen:
                    if now["turns"] // 10 > seen // 10 or not alive:
                        print(line(now), flush=True)
                        rec["checks"].append(now)
                    seen, moved, rec["now"] = now["turns"], time.time(), now
                    save(rec)
                    why = failed(args.need, now, done)
                    if why:
                        rec["stop"], rec["why"] = "stopped early", why
                    elif now["cost"] >= args.max_cost:
                        rec["stop"], rec["why"] = "stopped early", f"it reached its cost cap of ${args.max_cost:.2f} at turn {now['turns']}"
                    elif now["silent"]:
                        rec["stop"], rec["why"] = "failed", ("the model is not answering (no tokens used on the last two turns). "
                                                             "Check the key and the balance")
                    elif now["alive"] == 0:
                        rec["stop"], rec["why"] = "stopped early", f"every being was dead at turn {now['turns']}"
            if rec["stop"] == "running" and not alive:
                ok = proc.returncode == 0 and now.get("turns", 0) >= args.turns
                rec["stop"] = "ran to the end" if ok else "failed"
                rec["why"] = "" if ok else f"the world stopped by itself at turn {now.get('turns', 0)}. See logs/{args.name}.terralingua.log and logs/{args.name}.proxy.log"
            if rec["stop"] == "running" and time.time() - moved > STALL:
                rec["stop"], rec["why"] = "failed", f"no new turn for {STALL // 60} minutes after turn {max(seen, 0)}"
            if rec["stop"] != "running":
                break
            time.sleep(10)
    finally:
        stop_group(proc)
        if rec["stop"] == "running":
            rec["stop"], rec["why"] = "failed", "the trial runner was interrupted"
        rec["now"] = numbers(run_dir) or rec["now"]
        if rec["now"] and (not rec["checks"] or rec["checks"][-1]["turns"] != rec["now"]["turns"]):
            rec["checks"].append(rec["now"])
        rec["ended"] = datetime.now().isoformat(timespec="seconds")
        save(rec)
    print(f"\n{args.name}: {rec['stop']}" + (f", {rec['why']}" if rec["why"] else ""))
    if rec["now"]:
        print(line(rec["now"]))
    print(f"Record: trials/{args.name}.json. World: make report RUNS={args.name}\n"
          f"Now add what you saw: scripts/trial.py --note {args.name} \"...\"")
    return 0


def table() -> str:
    recs = records()
    rows = ["# Reunion trials", "",
            "Short tries at a world where beings deal with each other, part for more than 20 turns and meet again. "
            "Each one is stopped as soon as a check fails. This page is written by `make trials` from the records in "
            "`trials/`. Do not edit it by hand. How to run one: `.claude/skills/reunion-trial/SKILL.md`.", "",
            f"{len(recs)} trials, ${sum(r['now'].get('cost', 0) for r in recs):.2f} in all.", "",
            "| Trial | Idea | Turns | Alive | Busy | Gifts | Thefts | Child requests | Pairs | Returns | With a past | Cost | How it ended |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in recs:
        n = r["now"] or dict.fromkeys(("turns", *NUMBERS), 0)
        rows.append(f"| `{r['name']}` | {r['idea']} | {n['turns']} of {r['turns_asked']} | {n['alive']} | {n['busy']} | {n['gifts']} | {n['takes']} | "
                    f"{n['asks']} | {n['pairs']} | {n['returns']} | {n['with_past']} | ${n['cost']:.2f} | {r['stop'].capitalize()} |")
    rows += ["", "## Each trial", ""]
    for r in recs:
        rows += [f"### `{r['name']}`", "", f"- **Idea:** {r['idea']}",
                 f"- **Settings:** {'villages, ' if r['villages'] else ''}`{' '.join(r['flags']) or 'the usual settings'}`",
                 f"- **Checks:** {', '.join(f'`{n}`' for n in r['needs']) or 'none'}. Cost cap ${r['max_cost']:.2f}",
                 f"- **How it ended:** {r['stop']}" + (f", {r['why']}" if r["why"] else ""),
                 f"- **What we saw:** {r['note'] or 'not written yet'}", ""]
    return "\n".join(rows)


if __name__ == "__main__":
    argv = sys.argv[1:]
    flags = argv[argv.index("--") + 1:] if "--" in argv else []
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("name", nargs="?", help="a new name, such as try_exo_1")
    parser.add_argument("--idea", help="one sentence: what this trial tries and why")
    parser.add_argument("--round", default=datetime.now().strftime("%Y-%m-%d"), help="trials that share a budget (default: today's date)")
    parser.add_argument("--villages", action="store_true", help="the two villages with a calendar (as make run-villages)")
    parser.add_argument("--turns", type=int, default=70, help="the most turns to run (default 70)")
    parser.add_argument("--need", type=parse_need, action="append", default=[], help="TURN:NUMBER:LEAST, stop the world unless NUMBER is at least LEAST by that turn")
    parser.add_argument("--max-cost", type=float, default=0.80, help="stop this trial at this many dollars (default 0.80)")
    parser.add_argument("--budget", type=float, default=float(os.environ.get("TRIAL_BUDGET", 5)), help="dollars for the whole round (default 5, or TRIAL_BUDGET)")
    parser.add_argument("--note", nargs=2, metavar=("NAME", "TEXT"), help="add what you saw to a finished trial")
    parser.add_argument("--close", metavar="NAME", help="finish the record of a trial whose runner was cut off, from its world's logs")
    parser.add_argument("--feed", metavar="NAME", help="print what happened in a trial's world, line by line")
    parser.add_argument("--table", action="store_true", help="print every trial and write docs/REUNION_TRIALS.md")
    args = parser.parse_args(argv[:argv.index("--")] if "--" in argv else argv)
    if args.note:
        path = RECORDS / f"{args.note[0]}.json"
        rec = json.loads(path.read_text(encoding="utf-8"))
        rec["note"] = args.note[1]
        save(rec)
    elif args.close:
        import world
        rec = json.loads((RECORDS / f"{args.close}.json").read_text(encoding="utf-8"))
        if rec["stop"] != "running":
            raise SystemExit(f"{args.close} is already closed: {rec['stop']}.")
        rec["now"] = numbers(world.LOGS / args.close) or rec["now"]
        why = failed([parse_need(n) for n in rec["needs"]], rec["now"], set()) if rec["now"] else None
        rec["stop"], rec["why"] = ("stopped early", why) if why else ("failed", "the trial runner was cut off before the world ended")
        rec["ended"] = datetime.now().isoformat(timespec="seconds")
        if rec["now"] and (not rec["checks"] or rec["checks"][-1]["turns"] != rec["now"]["turns"]):
            rec["checks"].append(rec["now"])
        save(rec)
        print(f"{args.close}: {rec['stop']}, {rec['why']}")
    elif args.feed:
        import world
        for e in world.read(world.LOGS / args.feed)["feed"]:
            print(f"{e['turn']:>4}  {e['text']}" + (f'  Said: "{e["said"][:160]}"' if e.get("said") else ""))
    elif args.table:
        TABLE.write_text(table() + "\n", encoding="utf-8")
        print(table())
    elif args.name:
        sys.exit(run(args, flags))
    else:
        parser.print_help()
