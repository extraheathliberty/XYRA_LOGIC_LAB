"""PM-DEV-001 research register structural checks only, not logic theorem certification."""
import json
from collections import Counter
from pathlib import Path
import unittest

PATH = Path(__file__).resolve().parents[1] / "registers" / "pm_dev_001_sections.json"
P1IA_PATH = PATH.parent / "p1_ia_groups.json"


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


class P1IADesignMappingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(P1IA_PATH.read_text(encoding="utf-8"))

    def test_five_original_groups_exact_order(self):
        actual = [(g["pm_group"], g["pm_title"], g["source_page"]) for g in self.data["development_groups"]]
        self.assertEqual(actual, [
            ("*1", "Primitive Ideas and Propositions", 95),
            ("*2", "Immediate Consequences of the Primitive Propositions", 102),
            ("*3", "The Logical Product of two Propositions", 114),
            ("*4", "Equivalence and Formal Rules", 120),
            ("*5", "Miscellaneous Propositions", 128),
        ])

    def test_research_only_no_unearned_certification(self):
        self.assertFalse(self.data["certified"])
        self.assertEqual(self.data["independent_assurance"], "NOT_PERFORMED")
        self.assertEqual(self.data["claim_level"], "GROUP TITLES AND PAGES SOURCE VERIFIED; SUBTHEOREMS NOT MAPPED")
        self.assertTrue(all(g["gate"] in {"G0_SOURCE_MAPPED", "G1_DESIGN_CANDIDATE"}
                            for g in self.data["development_groups"]))

    def test_each_group_has_explicit_limitations_and_acceptance(self):
        for g in self.data["development_groups"]:
            with self.subTest(group=g["id"]):
                self.assertTrue(g["limitations"])
                self.assertTrue(g["design_contract"])
                self.assertTrue(g["acceptance"])
                self.assertEqual(len(set(g["acceptance"])), len(g["acceptance"]))


if __name__ == "__main__":
    unittest.main()
