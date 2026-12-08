import importlib
import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path
from integration_layer.tl_agent import TerraLinguaAgent
from helpers import start_and_log_process as start

TL_DIR = Path(__file__).resolve().parent / "terralingua"
FORK_DIR = Path(__file__).resolve().parent / "terralingua-relational-memory"
# Where the proxy listens. Two worlds at once need two proxies, so a second
# world sets TL_PORT (scripts/trial.py does). It uses this port and the next.
PORT = int(os.environ.get("TL_PORT", 9000))

# Our memory runner on the newer engine (Ben's fork), starting from the paper's
# core settings. It asks for the paper's DeepSeek model on ports 9000/9001, so
# every request goes through the proxy, which sends it to MODEL_NAME.
# Food is tight on purpose: about one piece of food spawns per turn, worth 8
# energy, while 10 beings each burn 1 per turn, so they compete for it. At 5,
# 7 of 10 beings starved by turn 60 and none had a child. Two food areas sit
# out of sight of each other, so groups form, part and meet again, and a
# reunion is when an old memory of someone matters.
# Beings live about 100 turns, and the first ones start at different ages so
# they do not all die together. The lineage rules (code/hou_memory/lineage.py)
# add reproductive pressure and witnessing: a child needs two parents who both
# agree and each gives 25 energy, families are told about each other, old
# beings are reminded that only children carry on, and beings see gifts,
# thefts, births, deaths and hunger in sight. Few free respawns, so the world
# continues mainly through births, and no births past 20 beings, the paper's
# population, so a baby boom cannot run up the bill.
HOU_SIM_ARGS = [
    "paper_core", "--model", "DeepSeek-R1-32", "--ports", f"[{PORT},{PORT + 1}]",
    "--init_agents", "10", "--min_agents", "2", "--max_agents", "20", "--agent_lifespan", "100", "--reproduction_cost", "50",
    "--scenario", "lineage", "--two_parent_spawn",
    "--grid_size", "30", "--vision_radius", "6", "--food_zones", "[[8,8],[22,22]]",
    "--init_food", "100", "--food_spawn_rate", "1", "--food-value", "8", "--stagger-ages", "0.5",
    "--max_history", "1", "--recent-turns", "1",
    "--memory-condition", "chained", "--memory-config", "../hou_memory/configs/memory.example.json",
    "--no-save_video",
]

# The same runner with two villages and a meeting ground (code/hou_memory/villages.py),
# built so beings part for a long time and meet again. These go on top of the
# settings above. The grid is larger so the three grounds are out of sight of
# each other. Beings outlive the run and the world holds 8, so the same beings
# are there at every gathering and a birth only replaces a death. Two pieces
# of food a turn, twice what 8 beings burn, because these beings forage badly.
# 180 turns is a first gathering and three more, each after 40 turns apart.
VILLAGE_SIM_ARGS = [
    "--scenario", "villages", "--init_agents", "8", "--max_agents", "8", "--agent_lifespan", "400", "--stagger-ages", "0",
    "--grid_size", "48", "--food_zones", "[[24,24]]", "--food_spawn_rate", "2",
]

# Two walled sectors (code/hou_memory/sectors.py), on top of the settings above.
# Walls stop movement and sight and the edge does not wrap, so beings stay apart
# until the world moves them. Every 30 turns, without warning, each sector sends
# the same number of beings to the other, picked from the pairs who gave, stole
# or had children together since the last move, so beings with a past meet
# again later. The engine grows the food in one tight patch at the centre of
# each sector, beside its landmark (sectors.py sets the patches from the grid
# size, so --grid_size can change), so beings gather there and the hungry see
# the fed. 1 piece a turn, worth 8 each: about 80% of what 10 beings burn, as
# in the settings above. 100 energy of food at the start (about 12 pieces), not
# 240, so hunger comes early: sectors_0_1 with 240 was under 20 energy on 14% of
# turns, sectors_0_2 with 100 on 35%, close to returning_2's 40%. The memory
# formula is returning, as in the busy base worlds; sectors_0_3 ran it with
# busy 4.8 (docs/INTEGRATION.md). The hunger note is off in sectors.py. With food spread over the whole
# sector instead, sectors_0 left beings alone on 44% of turns (docs/SECTORS.md). Lives of about 150 turns (the engine
# varies them by up to 20%) bring births inside the run while each being still
# lives through several moves, and 16 beings at most keeps births in check.
# The grid is 32, not 48: in the scripted test, beings at 48 met again far less
# often.
SECTOR_SIM_ARGS = [
    "--scenario", "sectors", "--init_agents", "10", "--max_agents", "16", "--agent_lifespan", "150", "--stagger-ages", "0.5",
    "--grid_size", "32", "--init_food", "100", "--food_spawn_rate", "1", "--memory-condition", "returning",
]

# The settings of the graded anchor_v1 worlds, on the older engine in code/terralingua.
# They were launched as chained, but the config file then reset the chained
# values, so what they really ran was learned. That is what this reproduces.
ANCHOR_SIM_ARGS = [
    "--model", "DeepSeek-R1-32", "--ports", "9000", "9001",
    "--init_agents", "8", "--agent_lifespan", "300", "--min_agents", "6",
    "--grid_size", "30", "--vision_radius", "6", "--food_zones", "15,15", "--init_food", "40",
    "--max_history", "1", "--recent-turns", "1",
    "--memory-condition", "learned", "--memory-config", "../hou_memory/configs/memory.example.json",
    "--save_root", "./logs_dev", "--no-save_video",
]


def run_proxy(**kwargs) -> None:
    """Start the TerraLingua agent."""
    # parameters to set model are configured with environment variables
    api_key = os.environ.get("OPENAI_API_KEY")
    api_url = os.environ.get("OPENAI_BASE_URL")
    model_name = os.environ.get("MODEL_NAME")
    if model_name is None:
        raise Exception("Must set environment variable MODEL_NAME")

    agent_conn = TerraLinguaAgent(
        model_name,
        tl_ports=(PORT, PORT + 1),
        reasoning_effort=os.environ.get("REASONING_EFFORT"),
        base_url=api_url,
        api_key=api_key,
    )
    agent_conn.start_tl_agent_and_block()


def run_terralingua(**kwargs) -> None:
    """ Starts the terrralingua simulation"""
    terralingua_cli = importlib.import_module("terralingua-relational-memory.terralingua.cli")
    tl_main = getattr(terralingua_cli, "main")
    PRESET = "paper_core"
    timesteps = 50 # example configuration
    tl_main([
        PRESET,
        "--max_ts", str(timesteps),
        "--init_agents", "4",
        "--grid_size", "20",
    ])


def replace_flags(base: list, extra: tuple) -> list:
    """The engine takes each flag once, so a flag in extra replaces the one in base.
    --x and --no-x are one setting, so FLAGS="--save_video" replaces --no-save_video."""
    def key(flag: str) -> str:
        return flag.split("=", 1)[0].removeprefix("--").removeprefix("no-")

    given = {key(f) for f in extra if f.startswith("--")}
    out, i = [], 0
    while i < len(base):
        size = 2 if base[i].startswith("--") and i + 1 < len(base) and not base[i + 1].startswith("--") else 1
        if key(base[i]) not in given:
            out += base[i:i + size]
        i += size
    return out + list(extra)


def run_hou_sim(name: str, ticks: str, extra: tuple = ()) -> None:
    """Starts our memory runner on the newer engine"""
    # The last memory flag wins, so make run CONDITION=actr replaces chained.
    condition = os.environ.get("MEMORY_CONDITION")
    subprocess.run(
        [str(FORK_DIR / ".venv/bin/python"), "../hou_memory/run_hou_new_engine.py",
         *replace_flags(HOU_SIM_ARGS, extra), *(["--memory-condition", condition] if condition else []),
         "--exp_name", name, "--max_ts", ticks],
        cwd=FORK_DIR,
        check=True,
    )


def run_anchor_sim(name: str, ticks: str) -> None:
    """Starts our memory runner on the older engine, with the anchor_v1 settings"""
    subprocess.run(
        [str(TL_DIR / ".venv/bin/python"), "../hou_memory/run_hou_experiment.py",
         "--exp_name", name, "--max_ts", ticks, *ANCHOR_SIM_ARGS],
        cwd=TL_DIR,
        check=True,
    )


def wait_for_proxy(port: int = PORT, timeout: float = 30) -> None:
    """TerraLingua gives up if no model answers at startup"""
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{port}/v1/models", timeout=1)
            return
        except OSError:
            time.sleep(0.5)
    raise RuntimeError("Proxy did not start, see logs/proxy.log")


def check_model(log: str, port: int = PORT) -> None:
    """One small question before the world starts. With a wrong key or an empty
    balance the sim still runs to the end, with every being failing every turn."""
    body = json.dumps({"model": "check", "messages": [{"role": "user", "content": 'Reply with only this JSON: {"ok": true}'}]})
    request = urllib.request.Request(f"http://127.0.0.1:{port}/v1/chat/completions", body.encode(), {"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(request, timeout=120)
    except OSError:
        said = Path(log).read_text(encoding="utf-8", errors="replace")
        why = ("The key was refused. Put a working key in code/terralingua/.env." if "401" in said or "API key" in said
               else "The account is out of credit: https://platform.openai.com/settings/organization/billing/" if "quota" in said or "credit" in said
               else f"See {log}.")
        raise SystemExit(f"The model did not answer, so no world was started. {why}")


if __name__ == "__main__":
    # usage: __main__.py [<exp_name> <ticks> [anchor | villages [flags] | sectors [flags] | flags]]   (or "fork" for the fork's paper_core demo)
    try:
        from dotenv import load_dotenv
        load_dotenv(TL_DIR / ".env")
    except ImportError:
        pass
    if "MODEL_NAME" not in os.environ:
        os.environ["MODEL_NAME"] = "gpt-5-mini"
        os.environ.setdefault("REASONING_EFFORT", "low")

    os.makedirs("logs", exist_ok=True)
    # A world on its own port keeps its own two logs, so worlds running at once do not share them
    own = f"{sys.argv[1]}." if "TL_PORT" in os.environ and sys.argv[1:] else ""
    PROXY_LOG = f"logs/{own}proxy.log"
    TERRALINGUA_LOG = f"logs/{own}terralingua.log"
    p1 = start(run_proxy, PROXY_LOG)
    procs = [p1]

    try:
        wait_for_proxy()
        check_model(PROXY_LOG)
        if sys.argv[1:] == ["fork"]:
            procs.append(start(run_terralingua, TERRALINGUA_LOG))
        else:
            args = sys.argv[1:]
            name = args[0] if args else "hou_sim"
            ticks = args[1] if len(args) > 1 else "50"
            if args[2:] == ["anchor"]:
                procs.append(start(run_anchor_sim, TERRALINGUA_LOG, name=name, ticks=ticks))
            else:  # flags after the turns, or after "villages" or "sectors", change a setting for this run only
                scenarios = {"villages": VILLAGE_SIM_ARGS, "sectors": SECTOR_SIM_ARGS}
                extra = (tuple(replace_flags(scenarios[args[2]], tuple(args[3:]))) if args[2:3] and args[2] in scenarios
                         else tuple(args[2:]))
                procs.append(start(run_hou_sim, TERRALINGUA_LOG, name=name, ticks=ticks, extra=extra))
        # Wait until the sim exits (or Ctrl+C); the proxy runs until stopped
        while procs[1].is_alive():
            procs[1].join(timeout=0.5)
        if sys.argv[1:] != ["fork"] and procs[1].exitcode == 0:
            # How the world did, and a model's short account of what happened (about a cent, NO_STORY=1 skips it)
            subprocess.run([sys.executable, "world.py", name, *([] if os.environ.get("NO_STORY") else ["--story"])],
                           cwd=Path(__file__).resolve().parent / "hou_memory")
    except KeyboardInterrupt:
        print("\nKeyboard interrupt received. Terminating processes...")
    finally:
        for p in procs:
            if p.is_alive():
                p.terminate()
        for p in procs:
            p.join()
    print("\nProgram Exited")
