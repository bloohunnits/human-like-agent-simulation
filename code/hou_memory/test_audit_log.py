"""The saved record of a turn must keep everything a tool reads."""
import json
import os
import unittest
from unittest import mock

from associative_memory import MEMORY_CONDITIONS, MemoryConfig
from audit_log import slim, with_text
from replay import replay_agent
from test_replay import live_session

SCORES = ["id", "relevance", "decay", "direct", "graph", "combined", "score", "solo_score", "g", "last_recalled",
          "selected", "reason", "graph_won", "selected_without_graph", "rescued"]


class SlimTest(unittest.TestCase):
    def setUp(self):
        config = MemoryConfig(**{**MEMORY_CONDITIONS["chained"], "threshold": .05})
        self.config, (self.lines, self.memories) = config, live_session(config, ticks=40)

    def test_every_memory_and_every_score_is_kept(self):
        for line in self.lines:
            saved = slim(line)
            self.assertEqual({k: v for k, v in saved.items() if k != "rows"}, {k: v for k, v in line.items() if k != "rows"})
            self.assertEqual([[r[k] for k in SCORES] for r in saved["rows"]], [[r[k] for k in SCORES] for r in line["rows"]])

    def test_a_memory_that_came_to_mind_keeps_every_path_and_the_rest_keep_the_strongest(self):
        trimmed = 0
        for line in self.lines:
            for full, saved in zip(line["rows"], slim(line)["rows"]):
                if full["selected"] or full["selected_without_graph"]:
                    self.assertEqual(saved["routes"], full["routes"])
                else:
                    self.assertEqual(saved["routes"], full["routes"][:1])
                    trimmed += len(full["routes"]) > 1
        self.assertGreater(trimmed, 0, "the session should have memories with more than one path")

    def test_text_is_left_to_the_memory_file_and_can_be_put_back(self):
        for line in self.lines:
            saved = slim(line)
            self.assertFalse(any("text" in r for r in saved["rows"]))
            self.assertEqual([r["text"] for r in with_text(saved, self.memories)["rows"]], [r["text"] for r in line["rows"]])
            known = {r["id"] for r in line["rows"][:1]}
            self.assertEqual(["text" in r for r in slim(line, known)["rows"]], [False] + [True] * (len(line["rows"]) - 1) if line["rows"] else [])

    def test_the_engine_record_is_not_changed(self):
        before = json.dumps(self.lines)
        for line in self.lines:
            slim(line)
        self.assertEqual(json.dumps(self.lines), before)

    def test_replay_gives_the_same_picks_from_saved_records(self):
        saved = [json.loads(json.dumps(slim(line))) for line in self.lines]
        full = replay_agent(self.lines, self.memories, self.config, token_counter=len)
        again = replay_agent(saved, self.memories, self.config, token_counter=len)
        self.assertEqual([(r["selected"], r["solo_selected"]) for r in again], [(r["selected"], r["solo_selected"]) for r in full])
        self.assertEqual([r["selected"] for r in again], [line["selected"] for line in self.lines])

    def test_full_audit_saves_the_record_whole(self):
        with mock.patch.dict(os.environ, {"FULL_AUDIT": "1"}):
            self.assertTrue(all(slim(line) is line for line in self.lines))


if __name__ == "__main__":
    unittest.main()
