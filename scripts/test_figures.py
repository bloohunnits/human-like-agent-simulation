"""Tests for scripts/figures.py: the counting behind the report's figures. No world, no grades and no model.

    cd scripts && ../code/terralingua/.venv/bin/python -m unittest test_figures
"""
import tempfile
import unittest
from pathlib import Path

import figures


class FiguresTest(unittest.TestCase):
    def test_sign_test_is_one_for_an_even_split_and_small_for_a_lopsided_one(self):
        self.assertEqual(figures.sign_test(5, 5), 1.0)
        self.assertEqual(figures.sign_test(0, 0), 1.0)
        self.assertAlmostEqual(figures.sign_test(1, 0), 1.0)
        self.assertAlmostEqual(figures.sign_test(5, 9), 0.424, places=3)
        self.assertLess(figures.sign_test(33, 6), 0.0001)
        self.assertEqual(figures.sign_test(33, 6), figures.sign_test(6, 33))

    def test_last_stretch_goes_back_until_a_long_gap(self):
        seen = [1, 2, 3, 40, 41, 50, 60, 100]
        self.assertEqual(figures.last_stretch(seen, 60, 20), 40)  # 3 to 40 is too long a gap
        self.assertEqual(figures.last_stretch(seen, 3, 20), 1)
        self.assertEqual(figures.last_stretch([], 60, 20), 60)

    def test_recalled_counts_a_reunion_when_an_old_memory_is_picked_on_its_turn(self):
        reunions = [{"tag": "being0", "turn": 60, "old": {"m1", "m2"}},
                    {"tag": "being0", "turn": 96, "old": {"m7"}},
                    {"tag": "being1", "turn": 60, "old": {"m3"}}]
        picks = {"being0": {60: ["m9", "m2"], 61: ["m7"], 96: ["m8"]}}  # being1 was never replayed
        self.assertEqual(figures.recalled(reunions, picks), 1)

    def test_situation_names_the_gift_only_at_a_reunion(self):
        gift = 'Chose action give: {"amount": 5, "target": "Ben"}. Nearby: Ben.'
        self.assertEqual(figures.situation(True, gift), "The gift")
        self.assertEqual(figures.situation(True, "Feedback: Ben gave you 3 energy."), "The gift")
        self.assertEqual(figures.situation(True, 'Chose action move: {"direction": "stay"}. Nearby: Ben.').replace("\n", " "), "Another moment with the partner")
        self.assertEqual(figures.situation(False, gift), "Not at a reunion")

    def test_tex_escapes_what_latex_would_trip_on(self):
        self.assertEqual(figures.tex('Saw a note: "marker_1" & 50% — done'), r"Saw a note: ``marker\_1'' \& 50\% --- done")

    def test_note_text_reads_a_json_note_and_leaves_free_text_alone(self):
        self.assertEqual(figures.note_text('{"allies":"Esme,Ben","energy":39.0}'), "allies: Esme,Ben; energy: 39.0")
        self.assertEqual(figures.note_text({"plan": "stay"}), "plan: stay")
        self.assertEqual(figures.note_text("seen:{Esme:(0,1)};plan:stay"), "seen:{Esme:(0,1)};plan:stay")

    def test_activity_counts_speech_gifts_thefts_and_deaths(self):
        feed = [{"kind": "gift", "text": "Ada tries to give Ben 5 energy."}, {"kind": "gift", "text": "Ben tries to give Ada 20 energy."},
                {"kind": "gift", "text": "Ada tries to give Ben 3 energy."}, {"kind": "take", "text": "Cleo tries to take 4 energy from Ada."},
                {"kind": "died", "text": "Dov died."}, {"kind": "return", "text": "Ada sees Ben again after 25 turns."}]
        got = figures.activity(feed, ["hi", "", None, "  ", "moving", "hi", "x", "y", "z", "w"], 10)
        self.assertEqual(got, {"turns": 10, "spoke": 70, "gifts": 3, "given": 28, "median": 5, "thefts": 1, "births": 0, "deaths": 1})
        self.assertEqual(figures.activity([], [], 0)["median"], 0)

    def test_bars_writes_a_chart_file(self):
        old, figures.OUT = figures.OUT, Path(tempfile.mkdtemp())
        try:
            figures.bars(figures.OUT / "chart.pdf", ["A", "B"], {"With": [(3, 4), (1, 2)], "Without": [(1, 4), (0, 0)]}, "Percent")
            self.assertGreater((figures.OUT / "chart.pdf").stat().st_size, 1000)
        finally:
            figures.OUT = old


if __name__ == "__main__":
    unittest.main()
