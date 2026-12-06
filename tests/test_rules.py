import json
from pathlib import Path
import unittest
from civiclens import analyze

SAMPLE = json.loads(Path("example.json").read_text())


class AnalysisTest(unittest.TestCase):
    def test_behavior(self):
        report = analyze(SAMPLE)
        self.assertEqual(report[0]["Variance percent"], -5)
        self.assertEqual(report[1]["Variance cents"], 60000)
        self.assertEqual(analyze({"budget": SAMPLE["budget"] * 2})[0]["Planned cents"], 240000)
        self.assertEqual(analyze({"budget": [{"category": "Transit", "planned_cents": 0, "actual_cents": 10}]})[0]["Variance percent"], "")

    def test_invalid_array_and_row(self):
        key = next(iter(SAMPLE))
        for data in [None, [], {}, {**SAMPLE, key: [None]},
                     {**SAMPLE, key: [{}] * 301}]:
            with self.subTest(data_type=type(data).__name__):
                with self.assertRaises(ValueError):
                    analyze(data)
