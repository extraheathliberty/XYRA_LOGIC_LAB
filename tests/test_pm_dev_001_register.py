"""PM-DEV-001 research register structural checks only, not logic theorem certification."""
import json
from collections import Counter
from pathlib import Path
import unittest

PATH = Path(__file__).resolve().parents[1] / "registers" / "pm_dev_001_sections.json"


class PMRegisterStructureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(PATH.read_text(encoding="utf-8"))

    def test_27_unique_sections_and_volume_distribution(self):
        sections = self.data["sections"]
        self.assertEqual(len(sections), 27)
        self.assertEqual(len({s["id"] for s in sections}), 27)
        self.assertEqual(dict(Counter(s["volume"] for s in sections)),
                         {"P1": 10, "P2": 10, "P3": 7})

    def test_no_implicit_admission_or_certification(self):
        for s in self.data["sections"]:
            with self.subTest(section=s["id"]):
                self.assertIs(s["pm_section_certified"], False)
                self.assertEqual(s["independent_assurance"], "NOT_PERFORMED")
                self.assertEqual(s["code_admission"], "NOT_ESTABLISHED")
                self.assertIn(s["gate"], {"G0", "G1", "G2_CANDIDATE"})
                self.assertNotEqual(s["historical_proof_mapping"], "CERTIFIED")

    def test_only_three_partial_code_fragments(self):
        candidates = [s["id"] for s in self.data["sections"]
                      if s["coverage"] in ("PARTIAL_IMPLEMENTATION", "EXPERIMENTAL")]
        self.assertEqual(candidates, ["P1-IA", "P1-IB", "P1-ID"])

    def test_ranges_nonempty_and_unique(self):
        ranges = [s["pm_numbered_range"] for s in self.data["sections"]]
        self.assertEqual(len(ranges), len(set(ranges)))
        self.assertTrue(all(s.startswith("*") and "–*" in s for s in ranges))


if __name__ == "__main__":
    unittest.main()
