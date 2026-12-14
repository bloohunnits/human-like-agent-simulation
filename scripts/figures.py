"""Rebuild the figures in the final report from the grades and the recorded worlds. No model and no cost.

    make figures                                                          all five, about 8 minutes
    code/terralingua/.venv/bin/python scripts/figures.py grades example   only the ones named

Each figure is written to output/figures/ and the counts behind it are printed.

  grades      grades.pdf      which memory the graders preferred, staged reunions next to the earlier worlds
  recall      recall.pdf      how often a memory of the returning partner is recalled on the reunion turn
  situations  situations.pdf  the staged scenes split by what the linked memory was
  models      models.tex      what beings did in a world, by model and settings
  example     example.tex     one staged reunion: the scene, both memories, what the being did and its note to itself

In the report these are Figure 6 (grades), Figure 7 (recall), Figure 8 (situations), Table 1 (models) and
Figure 9 (example), as numbered on 2026-12-14. Their labels in the LaTeX source are fig:grades, fig:recall,
fig:situation, tab:models and fig:example. example.tex needs \\usepackage{array}.

The grades come from shared_grading/ (make share-grades NAME=you). recall replays recorded worlds, which
are not in git: make worlds RUNS="pairs_returning_1 pairs_returning_3" gets them. Only grades needs no world.
"""
import json
import re
import sys
from collections import Counter
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code" / "hou_memory"))
OUT = ROOT / "output" / "figures"

STAGED_SET, EARLIER_SET = "pairs_v1", "anchor_v4"
STAGED = ["pairs_returning_1", "pairs_returning_3"]
# The eight worlds the returning formula never saw when its settings were picked (docs/INTEGRATION.md).
EARLIER = ["newengine_1", "newengine_2", "newengine_3"] + [f"paper_mini_300_{i}" for i in range(2, 7)]
# Label, worlds, and whether only reunions with a history count. Earlier worlds almost never have one.
RECALL = [("Staged", STAGED, True), ("Staged, newer model", ["pairs_terra_1"], True), ("Not staged", EARLIER, False)]
FORMULAS = {"returning": "With links", "hou": "Without links", "actr": "ACT-R"}
BARS = ["returning", "hou"]  # add "actr" for a third bar. Its counts are printed either way.
SETTLED = 30  # a reunion counts after this turn
NEAR = 3      # a scene is at a reunion on the reunion turn and the two after it
# World, model, settings. The first two are 100-turn pilots with the settings of the TerraLingua paper (docs/WORLD_LOG.md, era 3).
MODELS = [("paper_nano", "GPT-5 Nano", "Paper"), ("paper_mini", "GPT-5 Mini", "Paper"),
          ("pairs_returning_1", "GPT-5 Mini", "Staged"), ("pairs_returning_3", "GPT-5 Mini", "Staged"),
          ("pairs_terra_1", "GPT-6.1 Terra", "Staged")]
EXAMPLE = ("pairs_returning_3", "Finn", 60)
COLORS = ["#2f6fb0", "#b8b8b8", "#e0a030"]


def sign_test(a: int, b: int) -> float:
    """Two-sided chance of a split at least this uneven if each side were as likely."""
    n = a + b
    return min(1.0, 2 * sum(comb(n, k) for k in range(min(a, b) + 1)) / 2 ** n) if n else 1.0


def last_stretch(seen: list[int], parted: int, away: int) -> int:
    """The first turn of the last time two beings were together: back from the parting turn until a gap of more than away."""
    start = parted
    for turn in sorted((t for t in seen if t <= parted), reverse=True):
        if start - turn > away:
            break
        start = turn
    return start


def recalled(reunions: list[dict], picks: dict) -> int:
    """How many reunions have one of the old memories among the memories picked on the reunion turn.
    picks is {being: {turn: [memory ids]}}."""
    return sum(bool(set(picks.get(r["tag"], {}).get(r["turn"], [])) & r["old"]) for r in reunions)


def situation(at_reunion: bool, memory_text: str) -> str:
    gift = re.search(r"Chose action (give|take)", memory_text) or "gave you" in memory_text or "stole" in memory_text.lower()
    return "Not at a reunion" if not at_reunion else "The gift" if gift else "Another moment\nwith the partner"


def tex(text: str) -> str:
    """Plain text made safe for LaTeX."""
    text = text.replace("\\", r"\textbackslash{}")
    text = re.sub(r"([&%$#_{}])", r"\\\1", text).replace("~", r"\textasciitilde{}").replace("^", r"\textasciicircum{}")
    text = re.sub(r'"([^"]*)"', r"``\1''", text)
    return text.replace("—", "---").replace("’", "'").replace("“", "``").replace("”", "''")


def note_text(note) -> str:
    """A being's note to itself as plain text. Notes are free text, and often JSON."""
    try:
        note = json.loads(note) if isinstance(note, str) else note
    except ValueError:
        return note
    return "; ".join(f"{k}: {v}" for k, v in note.items()) if isinstance(note, dict) else str(note)


def bars(path: Path, groups: list[str], series: dict[str, list[tuple[int, int]]], ylabel: str) -> None:
    """A grouped bar chart of percentages. Each bar is (count, out of) and is labelled with both."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    width = 0.8 / len(series)
    for i, (name, values) in enumerate(series.items()):
        xs = [g + (i - (len(series) - 1) / 2) * width for g in range(len(groups))]
        drawn = ax.bar(xs, [100 * a / n if n else 0 for a, n in values], width * 0.92, label=name, color=COLORS[i])
        ax.bar_label(drawn, [f"{a} of {n}" for a, n in values], fontsize=8, padding=2)
    ax.set_xticks(range(len(groups)), groups, fontsize=9)
    ax.set_ylabel(ylabel, fontsize=9)
    ax.set_ylim(0, 108)
    ax.spines[["top", "right"]].set_visible(False)
    if len(series) > 1:
        ax.legend(frameon=False, fontsize=9)
    fig.tight_layout()
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(path)
    plt.close(fig)


def reunions_of(run_dir: Path, history: bool) -> list[dict]:
    """Each time a being sees someone again after more than world.AWAY turns apart, with the ids of its
    memories of that someone from their last stretch together. history keeps only the reunions where one
    gave to, took from or asked the other for a child before they parted."""
    import world
    logs = run_dir / "agent_logs"
    steps, out = world._steps(logs), []
    for e in world.read(run_dir)["feed"]:
        if e["kind"] != "return" or e["turn"] <= SETTLED or (history and not e["past"]):
            continue
        other, apart = re.match(r"\w+ sees (\w+) again after (\d+) turns\.", e["text"]).groups()
        parted = e["turn"] - int(apart)
        seen = [t for t, rec in steps[e["tag"]].items() if other in {name for name, _ in world._in_view(rec)}]
        start = last_stretch(seen, parted, world.AWAY)
        memories = json.loads((logs / f"{e['tag']}_hou_memory.json").read_text(encoding="utf-8"))["memories"]
        out.append({"tag": e["tag"], "turn": e["turn"],
                    "old": {m["memory_id"] for m in memories if start <= m["t_created"] <= parted and other in m["text"]}})
    return out


def verdicts(card_set: str) -> dict:
    """The answer most graders gave on each scene of a set, counted."""
    import judging
    v = judging.results(card_set)["verdicts"]
    return {"scenes": sum(v.values()), "linked": v.get("linked", 0), "displaced": v.get("pushed", 0),
            "same": v.get("both", 0) + v.get("neither", 0), "split": v.get("no majority", 0), "unanswered": v.get("not answered", 0)}


def fig_grades() -> None:
    sets = {"Staged reunions": verdicts(STAGED_SET), "Earlier worlds": verdicts(EARLIER_SET)}
    kinds = {"linked": "Preferred the\nlinked memory", "displaced": "Preferred the\ndisplaced memory", "same": "Same or neither", "split": "Graders split"}
    bars(OUT / "grades.pdf", list(kinds.values()), {f"{name} ({v['scenes']} scenes)": [(v[k], v["scenes"]) for k in kinds] for name, v in sets.items()},
         "Scenes (%)")
    for name, v in sets.items():
        print(f"grades      {name}: {v}, sign test p = {sign_test(v['linked'], v['displaced']):.2g}")


def fig_recall() -> None:
    from replay import LOGS, replay_run
    missing = [w for _, worlds, _ in RECALL for w in worlds if not (LOGS / w).is_dir()]
    if missing:
        raise SystemExit(f'recall needs worlds that are not here: make worlds RUNS="{" ".join(missing)}"')
    counts = []
    for label, worlds, history in RECALL:
        total = Counter()
        for w in worlds:
            check, results = replay_run(LOGS / w, list(FORMULAS))
            if check["matched"] != check["ticks"]:
                raise SystemExit(f"{w}: replay gave the recorded picks on {check['matched']} of {check['ticks']} turns. Not trusted.")
            reunions = reunions_of(LOGS / w, history)
            total["n"] += len(reunions)
            for f in FORMULAS:
                total[f] += recalled(reunions, {tag: {r["tick"]: r["selected"] for r in rows} for tag, rows in results[f].items()})
            print(f"recall      {w}: replay matches on {check['ticks']} turns, {len(reunions)} reunions", flush=True)
        counts.append(total)
        print(f"recall      {label}: {total['n']} reunions, " + ", ".join(f"{FORMULAS[f]} {total[f]}" for f in FORMULAS), flush=True)
    bars(OUT / "recall.pdf", [label for label, _, _ in RECALL], {FORMULAS[f]: [(c[f], c["n"]) for c in counts] for f in BARS},
         "Reunions where the old memory\nwas recalled (%)")


def fig_situations() -> None:
    import judging
    import world
    from replay import LOGS
    missing = [w for w in STAGED if not (LOGS / w).is_dir()]
    if missing:
        raise SystemExit(f'situations needs worlds that are not here: make worlds RUNS="{" ".join(missing)}"')
    near = {w: {(e["tag"], e["turn"] + d) for e in world.read(LOGS / w)["feed"] if e["kind"] == "return" and e["past"] for d in range(NEAR)}
            for w in STAGED}
    asked, table = judging.pair_ratings(STAGED_SET), {}
    for task in (t for t in judging.tasks(STAGED_SET) if "pair" in t):
        votes = [rows[task["id"]]["answer"] for rows in asked.values() if task["id"] in rows]
        top = Counter(votes).most_common(1)
        linked = task["pair"]["linked"]
        seal = linked["sealed"]
        kind = situation((seal["agent_tag"], seal["tick"]) in near.get(seal["run"], ()), linked["memory"]["text"])
        table.setdefault(kind, Counter()).update(scenes=1, linked=bool(top and top[0][0] == "linked" and top[0][1] > len(votes) / 2))
    order = [k for k in ("The gift", "Another moment\nwith the partner", "Not at a reunion") if k in table]
    bars(OUT / "situations.pdf", order, {"": [(table[k]["linked"], table[k]["scenes"]) for k in order]}, "Scenes where graders preferred\nthe linked memory (%)")
    print("situations  " + ", ".join(f"{k.replace(chr(10), ' ')}: {table[k]['linked']} of {table[k]['scenes']}" for k in order))


def activity(feed: list[dict], messages: list, being_turns: int) -> dict:
    """What happened in a world: how often beings spoke, what they gave and took, who died.
    feed is world.read()["feed"]. messages has one entry for each being-turn, empty when nothing was said."""
    gifts = sorted(int(n) for e in feed if e["kind"] == "gift" for n in re.findall(r"(\d+) energy", e["text"]))
    count = lambda kind: sum(e["kind"] == kind for e in feed)
    return {"turns": being_turns, "spoke": round(100 * sum(bool(m and m.strip()) for m in messages) / max(1, being_turns)),
            "gifts": len(gifts), "given": sum(gifts), "median": gifts[len(gifts) // 2] if gifts else 0,
            "thefts": count("take"), "births": count("born"), "deaths": count("died")}


def fig_models() -> None:
    import world
    from replay import LOGS
    missing = [w for w, _, _ in MODELS if not (LOGS / w).is_dir()]
    if missing:
        raise SystemExit(f'models needs worlds that are not here: make worlds RUNS="{" ".join(missing)}"')
    # Short heads so the table fits a page. The report's caption says what each one means.
    heads = {"turns": "Turns", "spoke": "Spoke", "gifts": "Gifts", "given": "Energy", "median": "Median",
             "thefts": "Thefts", "births": "Births", "deaths": "Deaths"}
    lines = []
    for w, model, settings in MODELS:
        facts = world.read(LOGS / w)
        steps = world._steps(LOGS / w / "agent_logs")
        a = activity(facts["feed"], [(rec.get("action") or {}).get("message") for rows in steps.values() for rec in rows.values()], facts["being_turns"])
        lines.append(f"{tex(model)} & {tex(settings)} & " + " & ".join(str(a[k]) for k in heads) + " \\\\")
        print(f"models      {w} ({model}, {settings}): {a}")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "models.tex").write_text(
        "% Made by scripts/figures.py from the worlds " + ", ".join(w for w, _, _ in MODELS).replace("_", "\\_") + ". Do not edit by hand.\n"
        "\\begin{tabular}{@{}ll" + "r" * len(heads) + "@{}}\n\\hline\nModel & Settings & " + " & ".join(heads.values()) + " \\\\\n\\hline\n"
        + "\n".join(lines) + "\n\\hline\n\\end{tabular}\n", encoding="utf-8")


def fig_example() -> None:
    import judging
    import world
    from replay import LOGS
    run, who, turn = EXAMPLE
    if not (LOGS / run).is_dir():
        raise SystemExit(f'example needs a world that is not here: make worlds RUNS="{run}"')
    pair = next(t["pair"] for t in judging.tasks(STAGED_SET) if "pair" in t and
                (t["pair"]["linked"]["sealed"]["run"], t["pair"]["linked"]["sealed"]["agent_name"], t["pair"]["linked"]["sealed"]["tick"]) == EXAMPLE)
    linked, pushed, seal = pair["linked"], pair["pushed"], pair["linked"]["sealed"]
    step = seal["next_step"]
    reunion = next(e["text"] for e in world.read(LOGS / run)["feed"] if e["kind"] == "return" and (e["tag"], e["turn"]) == (seal["agent_tag"], turn))
    notes = {int(r["timestamp"]): note_text(r["internal_memory"]) for r in
             map(json.loads, (LOGS / run / "agent_logs" / f"{seal['agent_tag']}.jsonl").read_text(encoding="utf-8").splitlines())
             if int(r["timestamp"]) in (turn - 1, turn)}
    votes = [rows[pair["pair_id"]]["answer"] for rows in judging.pair_ratings(STAGED_SET).values() if pair["pair_id"] in rows]
    rows = [("The reunion", f"Turn {turn}. {reunion} " + " ".join(line.strip("()") for line in judging._now(linked["scene"], who))),
            (f"Recalled with links ({linked['memory']['ticks_ago']} turns old)", judging.plain(linked["memory"]["text"])),
            (f"Recalled without links ({pushed['memory']['ticks_ago']} turns old)", judging.plain(pushed["memory"]["text"])),
            (f"What {who} did", f"{judging._deed(step['action'], step['params'], who)} {who} said \"{step['message']}\""),
            ("Note to self, the turn before", notes[turn - 1]),
            ("Note to self, this turn", notes[turn])]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "example.tex").write_text(
        f"% Made by scripts/figures.py from {STAGED_SET}: {run}, {who}, turn {turn}. Do not edit by hand.\n"
        "\\begin{tabular}{@{}>{\\raggedright\\arraybackslash}p{0.24\\linewidth}p{0.72\\linewidth}@{}}\n\\hline\n"
        + "".join(f"\\textbf{{{tex(a)}}} & {tex(b)} \\\\\n\\hline\n" for a, b in rows) + "\\end{tabular}\n", encoding="utf-8")
    for a, b in rows:
        print(f"example     {a}: {b}")
    print(f"example     graders who preferred the linked memory: {votes.count('linked')} of {len(votes)}")


FIGURES = {"grades": fig_grades, "recall": fig_recall, "situations": fig_situations, "models": fig_models, "example": fig_example}

if __name__ == "__main__":
    names = sys.argv[1:] or list(FIGURES)
    if unknown := [n for n in names if n not in FIGURES]:
        raise SystemExit(f"No figure named {', '.join(unknown)}. There are: {', '.join(FIGURES)}")
    for name in names:
        FIGURES[name]()
    print(f"Written to {OUT.relative_to(ROOT)}/")
