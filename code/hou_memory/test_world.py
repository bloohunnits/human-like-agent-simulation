import json
import tempfile
import unittest
from pathlib import Path

import world


def step(tick, who, action, params, sees, energy=50, said=""):
    return json.dumps({"timestamp": str(tick), "agent": who, "action": {"action": action, "params": params, "message": said},
                       "observation": {"observation": str({"(0, 2)": sees}), "energy": str(energy), "incoming_broadcasts": "{}"}})


class WorldTest(unittest.TestCase):
    def setUp(self):
        self.run = Path(tempfile.mkdtemp()) / "tiny"
        logs = self.run / "agent_logs"
        logs.mkdir(parents=True)
        # Ada sees Ben on turn 0, not for 30 turns, then again. She gives once and is hungry twice.
        ada = [step(0, "Ada", "move", {"direction": "up"}, ["Ben", "8.0"])]
        ada += [step(t, "Ada", "move", {"direction": "up"}, ["8.0"], energy=10 if t < 3 else 50) for t in range(1, 31)]
        ada += [step(31, "Ada", "give", {"target": "Ben", "amount": 5}, ["Ben"], said="Here.")]
        (logs / "being0.jsonl").write_text("\n".join(ada) + "\n", encoding="utf-8")
        (logs / "being1.jsonl").write_text(step(31, "Ben", "move", {"direction": "stay"}, ["Ada"]) + "\n", encoding="utf-8")
        (logs / "being0_genome.json").write_text("{}", encoding="utf-8")
        (self.run / "agent_names.json").write_text(json.dumps({"being0": "Ada", "being1": "Ben"}), encoding="utf-8")
        (self.run / "agent_events.json").write_text(json.dumps({"being1": {"spawn_time": 31, "death_time": 31, "death_reason": "hunger"}}), encoding="utf-8")

    def test_the_numbers_and_the_story(self):
        r = world.read(self.run)
        self.assertEqual((r["turns"], r["beings_n"], r["being_turns"]), (32, 2, 33))
        self.assertEqual(r["busy"], round(100 / 33, 1))  # one gift in 33 turns
        self.assertEqual(r["returns"], 1)  # Ada sees Ben again after 31 turns. Ben never saw Ada before.
        self.assertEqual([(e["turn"], e["kind"]) for e in r["feed"]], [(31, "return"), (31, "gift"), (31, "died")])  # seeing comes before doing
        self.assertIn("Ada sees Ben again after 31 turns. They have no past.", [e["text"] for e in r["feed"]])
        self.assertEqual((r["with_past"], r["in_need"], [g["n"] for g in r["gaps"]]), (0, 0, [1, 0, 0]))
        self.assertEqual([(row["from"], row["hungry"], row["gift"], row["return"]) for row in r["table"]], [(0, 10, 0, 0), (20, 0, 1, 1)])
        ben = next(b for b in r["beings"] if b["name"] == "Ben")
        self.assertEqual((ben["died"], ben["why"]), (31, "hunger"))

    def test_a_return_between_beings_with_a_past(self):
        logs = self.run / "agent_logs"
        lines = (logs / "being0.jsonl").read_text(encoding="utf-8").splitlines()
        lines[0] = step(0, "Ada", "take", {"target": "Ben", "amount": 2}, ["Ben"])
        lines[31] = step(31, "Ada", "move", {"direction": "up"}, ["Ben"], energy=5)
        (logs / "being0.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
        r = world.read(self.run)
        self.assertEqual((r["returns"], r["with_past"], r["in_need"]), (1, 1, 1))
        self.assertIn("Ada sees Ben again after 31 turns. Before they parted, on turn 0: Ada tries to take 2 energy from Ben.", [e["text"] for e in r["feed"]])

    def test_one_turn_in_plain_words(self):
        t = world.turn(self.run, "being0", 31)
        self.assertEqual((t["who"], t["energy"], t["said"]), ("Ada", "50", "Here."))
        self.assertEqual(t["saw"], ["Ben is 2 steps away."])
        self.assertEqual(t["did"], "Ada tries to give Ben 5 energy.")
        with self.assertRaises(ValueError):
            world.turn(self.run, "being1", 5)

    def test_a_sectors_world_says_where_the_walls_are(self):
        logs = self.run / "agent_logs"
        lines = (logs / "being0.jsonl").read_text(encoding="utf-8").splitlines()
        rec = json.loads(lines[31])
        rec["observation"]["walls"] = [{"side": "east", "after": 3}, {"side": "north", "after": 0}]
        lines[31] = json.dumps(rec)
        (logs / "being0.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
        t = world.turn(self.run, "being0", 31)
        self.assertEqual(t["saw"], ["Ben is 2 steps away.", "Wall to the east, 3 steps away.", "Wall to the north, right beside them."])

    def test_what_came_to_mind_is_read_from_the_memory_file_when_the_record_has_no_text(self):
        logs = self.run / "agent_logs"
        (logs / "being0_hou_memory.json").write_text(json.dumps({"memories": [
            {"memory_id": "m1", "text": 'Chose action move: {"direction": "up"}. Nearby: Ben.', "t_created": 0},
            {"memory_id": "m2", "text": "Not this one, the record has its own.", "t_created": 29}]}), encoding="utf-8")
        record = {"schema_version": 1, "event_id": "being0:retrieval:31", "tick": 31, "selected": ["m1"], "solo_selected": ["m2"],
                  "rows": [{"id": "m1", "routes": []}, {"id": "m2", "routes": [], "text": 'Chose action move: {"direction": "down"}. Nearby: Cleo.'}]}
        (logs / "being0_memory_audit.jsonl").write_text(json.dumps(record) + "\n", encoding="utf-8")
        mind = world.turn(self.run, "being0", 31)["mind"]
        self.assertEqual([(m["how"], m["ago"]) for m in mind], [("came to mind through a link", 31), ("pushed out by a linked memory", 2)])
        self.assertIn("(Ben is nearby.)", mind[0]["lines"])
        self.assertIn("(Cleo is nearby.)", mind[1]["lines"])


if __name__ == "__main__":
    unittest.main()
