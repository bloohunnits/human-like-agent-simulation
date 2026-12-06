"""The trial runner's checks and its budget, with no world and no model."""
import argparse
import tempfile
import unittest
from pathlib import Path

import trial

NOW = {"turns": 12, "alive": 8, "busy": 6.0, "gifts": 1, "takes": 2, "asks": 0, "pairs": 1, "returns": 0, "with_past": 0, "hungry": 30, "cost": 0.1}


class TrialTest(unittest.TestCase):
    def test_a_check_is_read_from_text(self):
        self.assertEqual(trial.parse_need("12:pairs:2"), {"turn": 12, "number": "pairs", "least": 2.0, "text": "12:pairs:2"})
        for bad in ("pairs:2", "12:friends:2", "12:pairs>=2"):
            with self.assertRaises(argparse.ArgumentTypeError):
                trial.parse_need(bad)

    def test_a_check_waits_for_its_turn_and_is_made_once(self):
        needs, done = [trial.parse_need("12:pairs:2"), trial.parse_need("40:with_past:1")], set()
        self.assertIsNone(trial.failed(needs, {**NOW, "turns": 11}, done))
        self.assertIn("pairs was 1", trial.failed(needs, NOW, done))
        self.assertIsNone(trial.failed(needs, NOW, done))  # already made
        self.assertIsNone(trial.failed(needs, {**NOW, "turns": 41, "with_past": 3}, done))

    def test_a_round_counts_a_running_trial_at_its_cap(self):
        old = trial.RECORDS
        trial.RECORDS = Path(tempfile.mkdtemp())
        try:
            trial.save({"name": "a", "round": "r1", "stop": "running", "max_cost": 0.8, "now": {"cost": 0.1}, "started": "1"})
            trial.save({"name": "b", "round": "r1", "stop": "stopped early", "max_cost": 0.8, "now": {"cost": 0.25}, "started": "2"})
            trial.save({"name": "c", "round": "r2", "stop": "ran to the end", "max_cost": 0.8, "now": {"cost": 0.7}, "started": "3"})
            self.assertAlmostEqual(trial.held("r1"), 1.05)
        finally:
            trial.RECORDS = old

    def test_numbers_of_a_recorded_world(self):
        import world
        run_dir = world.LOGS / "villages_2"
        if not run_dir.is_dir():
            self.skipTest("needs the villages_2 world: make worlds RUNS=villages_2")
        now = trial.numbers(run_dir)
        self.assertEqual((now["returns"], now["with_past"], now["gifts"], now["takes"]), (72, 0, 3, 21))
        self.assertFalse(now["silent"])


if __name__ == "__main__":
    unittest.main()
