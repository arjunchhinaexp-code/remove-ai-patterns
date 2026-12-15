"""Run from any directory with Python 3.10+."""

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SkillTests(unittest.TestCase):
    def test_examples(self):
        guide = (ROOT / "references/field-guide.md").read_text(encoding="utf-8")
        fields = guide.split("\n## ")[1:]
        self.assertEqual(len(fields), 20)
        exercises = set()
        for field in fields:
            rows = re.findall(r"^\| (\d+)\. ([^|]+) \| ([^|]+) \| ([^|]+) \|$", field, re.M)
            self.assertEqual(len(rows), 5)
            for number, pattern, draft, edit in rows:
                self.assertEqual(int(number), len(exercises) + 1)
                exercises.add(pattern)
                self.assertNotEqual(draft, edit)
                for token in re.findall(r"\d+|MUST|SHOULD|MAY", draft):
                    self.assertIn(token, edit)
        self.assertEqual(len(exercises), 100)
        reading = (ROOT / "references/reading.md").read_text(encoding="utf-8")
        self.assertEqual(reading.count("\n> "), 28)

    def test_links(self):
        for source in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", source.read_text(encoding="utf-8")):
                if not link.startswith("https://"):
                    self.assertTrue((source.parent / link.split("#")[0]).is_file(), link)

    def test_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            draft = Path(directory) / "draft.txt"
            sample = Path(directory) / "sample.txt"
            empty = Path(directory) / "empty.txt"
            draft.write_text("We saw rain. We saw rain!\n\nHowever, we stayed.", encoding="utf-8")
            sample.write_text("go " * 50, encoding="utf-8")
            empty.write_text("", encoding="utf-8")
            command = [sys.executable, str(ROOT / "scripts/analyze_text.py")]
            result = json.loads(subprocess.check_output(
                [*command, draft, "--revision", empty, "--sample", sample, "--sample", empty]
            ))
            stats = result["draft"]
            self.assertEqual(stats["words"], 9)
            self.assertEqual(stats["sentence_words"]["sd"], 0)
            self.assertEqual(stats["paragraph_words"]["mean"], 4.5)
            self.assertEqual(stats["repeated_openings"], {"we saw": 2})
            self.assertEqual(stats["repeated_trigrams"], {"we saw rain": 2})
            self.assertEqual(stats["transition_starts_per_100_sentences"], 33.33)
            self.assertEqual(stats["punctuation_counts"]["!"], 1)
            self.assertIsNone(stats["mean_unique_fraction_50"])
            self.assertEqual(result["samples"][0]["mean_unique_fraction_50"], 0.02)
            self.assertEqual(result["revision"], result["samples"][1])
            self.assertEqual(result["revision_to_draft_words"], 0)
            self.assertIsNone(json.loads(subprocess.check_output(
                [*command, empty, "--revision", draft]
            ))["revision_to_draft_words"])


if __name__ == "__main__":
    unittest.main()
