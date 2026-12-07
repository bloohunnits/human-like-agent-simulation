import tarfile
import tempfile
import unittest
from pathlib import Path

import grades

HEAD = "pair_id,answer,reason,text_hash,saved_at\n"
DEC_7 = 1796660000.0  # 2026-12-07


class GradesTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.sets, self.shared = self.root / "sets", self.root / "shared"
        (self.sets / "anchor_v4").mkdir(parents=True)

    def write(self, name, n):
        (self.sets / "anchor_v4" / name).write_text(HEAD + "".join(f"p{i},linked,,h,{DEC_7 + i}\n" for i in range(n)))

    def test_a_packed_file_is_named_by_grader_set_and_day_and_loads_back(self):
        self.write("pairs_ann.csv", 3)
        (self.sets / "anchor_v4" / "cards.jsonl").write_text("big")
        (packed,) = grades.pack("ann", self.sets, self.shared)
        self.assertRegex(packed.name, r"^ann_anchorv4_0[67]12\.tar\.gz$")
        with tarfile.open(packed) as tar:
            self.assertEqual(tar.getnames(), ["anchor_v4/pairs_ann.csv"])  # the grades and nothing else
        (self.sets / "anchor_v4" / "pairs_ann.csv").unlink()
        self.assertEqual(len(grades.unpack(self.sets, self.shared)), 1)
        self.assertEqual(len(grades.rows((self.sets / "anchor_v4" / "pairs_ann.csv").read_text())), 3)

    def test_loading_never_replaces_a_longer_file_and_reads_only_grade_files(self):
        self.write("pairs_ann.csv", 2)
        grades.pack("ann", self.sets, self.shared)
        self.write("pairs_ann.csv", 5)
        with tarfile.open(self.shared / "odd.tar.gz", "w:gz") as tar:
            for arcname in ("anchor_v4/cards.jsonl", "../pairs_ann.csv", "other_set/pairs_ann.csv"):
                tar.add(self.sets / "anchor_v4" / "pairs_ann.csv", arcname=arcname)
        (line,) = grades.unpack(self.sets, self.shared)
        self.assertIn("kept yours", line)
        self.assertEqual(len(grades.rows((self.sets / "anchor_v4" / "pairs_ann.csv").read_text())), 5)
        self.assertEqual(sorted(p.name for p in self.sets.rglob("*") if p.is_file()), ["pairs_ann.csv"])


if __name__ == "__main__":
    unittest.main()
