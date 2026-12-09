"""PM-DEV-001 research register structural checks only, not logic theorem certification."""
import json
from collections import Counter
from pathlib import Path
import unittest

PATH = Path(__file__).resolve().parents[1] / "registers" / "pm_dev_001_sections.json"
P1IA_PATH = PATH.parent / "p1_ia_groups.json"
PRIMITIVES_PATH = PATH.parent / "p1_ia_01_primitives.json"
CONSEQUENCES_PATH = PATH.parent / "p1_ia_02_consequences.json"
THEOREMS_PATH = PATH.parent / "p1_ia_02a_theorems.json"
DERIVATIONS_PATH = PATH.parent / "p1_ia_02b_derivations.json"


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


class P1IA01PrimitiveInventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(PRIMITIVES_PATH.read_text(encoding="utf-8"))

    def test_source_numbered_units_complete_and_unique(self):
        expected = ["*1.01", "*1.1", "*1.11", "*1.2", "*1.3", "*1.4",
                    "*1.5", "*1.6", "*1.7", "*1.71", "*1.72"]
        actual = [item["id"] for item in self.data["nodes"]]
        self.assertEqual(actual, expected)
        self.assertEqual(len(set(actual)), 11)

    def test_primitive_ideas_and_category_separation(self):
        self.assertEqual(len(self.data["primitive_ideas"]), 6)
        classes = {item["id"]: item["classification"] for item in self.data["nodes"]}
        self.assertEqual(classes["*1.01"], "DEFINITION")
        self.assertEqual(classes["*1.1"], "INFERENCE_PRINCIPLE")
        self.assertEqual(classes["*1.11"], "TYPE_SENSITIVE_INFERENCE")
        self.assertEqual(classes["*1.72"], "TYPE_IDENTIFICATION")
        self.assertTrue(all(classes[f"*1.{n}"] == "PRIMITIVE_SCHEMA"
                            for n in range(2, 7)))

    def test_design_does_not_assert_mathematical_admission(self):
        self.assertEqual(self.data["status"], "DESIGN_ONLY")
        self.assertEqual(self.data["independent_assurance"], "NOT_PERFORMED")
        self.assertFalse(self.data["committee_admission"])
        self.assertFalse(self.data["executive_activation"])
        for item in self.data["nodes"]:
            with self.subTest(item=item["id"]):
                self.assertEqual(item["implementation_claim"], "NOT_ADMITTED")
                self.assertEqual(item["historical_equivalence"], "PENDING_INDEPENDENT_REVIEW")
                self.assertEqual(item["test_claim"], "DESIGN_SPEC_ONLY")


class P1IA02SourceInventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(CONSEQUENCES_PATH.read_text(encoding="utf-8"))

    def test_numbered_entries_are_unique_and_count_matches(self):
        records = self.data["records"]
        self.assertEqual(len(records), self.data["source_listed_numbered_entries"])
        self.assertEqual(len(records), len(set(item["id"] for item in records)))
        self.assertEqual(records[0]["id"], "*2.01")
        self.assertEqual(records[-1]["id"], "*2.86")

    def test_essential_named_results_are_mapped(self):
        known = {item["id"]: item["kind"] for item in self.data["records"]}
        required = {
            "*2.01": "REDUCTIO",
            "*2.02": "SIMPLIFICATION",
            "*2.05": "SYLLOGISM",
            "*2.06": "SYLLOGISM",
            "*2.08": "IDENTITY",
            "*2.11": "EXCLUDED_MIDDLE",
            "*2.31": "DISJUNCTION_ASSOCIATIVITY",
            "*2.32": "DISJUNCTION_ASSOCIATIVITY",
            "*2.33": "BRACKET_ABBREVIATION",
        }
        for number, kind in required.items():
            self.assertEqual(known[number], kind)

    def test_no_equation_or_derivation_certification(self):
        self.assertFalse(self.data["historical_certification"])
        self.assertEqual(self.data["independent_assurance"], "NOT_PERFORMED")
        self.assertEqual(self.data["executive_trials"], "HOLD")
        for item in self.data["records"]:
            with self.subTest(item=item["id"]):
                self.assertFalse(item["formula_verified_from_primary_image"])
                self.assertFalse(item["proof_dependencies_verified"])
                self.assertEqual(item["gate"], "G0_SOURCE_MAPPED")
                self.assertEqual(item["proof_replay_status"], "NOT_ATTEMPTED")


class P1IA02AModernSemanticOracleTests(unittest.TestCase):
    """Independent test-only truth-table oracle; not PM proof reproduction."""
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(THEOREMS_PATH.read_text(encoding="utf-8"))

    @staticmethod
    def imp(a,b):
        return (not a) or b

    def test_2_01_classical_tautology(self):
        for p in (False, True):
            with self.subTest(p=p):
                self.assertTrue(self.imp(self.imp(p,not p),not p))

    def test_2_02_classical_tautology(self):
        for p in (False, True):
            for q in (False, True):
                with self.subTest(p=p,q=q):
                    self.assertTrue(self.imp(q,self.imp(p,q)))

    def test_adversarial_negative_controls(self):
        imp = self.imp
        p,q = False,True
        self.assertTrue(imp(p,q))
        self.assertTrue(q)
        self.assertFalse(p)
        self.assertFalse(imp(imp(p,not p),p))
        self.assertFalse(imp(q,imp(q,p)))

    def test_unqualified_pm_proofs_cannot_be_claimed(self):
        self.assertEqual(self.data["status"], "DESIGN_ONLY")
        self.assertFalse(self.data["original_pm_proofs_verified"])
        self.assertEqual(self.data["independent_assurance"], "NOT_PERFORMED")
        self.assertEqual(self.data["executive_authorization"], "HOLD")
        self.assertEqual([c["pm"] for c in self.data["cases"]], ["*2.01","*2.02"])
        self.assertTrue(all(not c["historical_proof_verified"] for c in self.data["cases"]))


class P1IA02BHistoricalDependencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads(DERIVATIONS_PATH.read_text(encoding="utf-8"))

    def test_exact_primitive_dependencies_and_step_roles(self):
        ps=self.data["proofs"]
        self.assertEqual([p["id"] for p in ps],["*2.01","*2.02"])
        self.assertEqual([p["steps"][0]["source"] for p in ps],["*1.2","*1.3"])
        for p in ps:
            with self.subTest(theorem=p["id"]):
                self.assertEqual(len(p["steps"]),2)
                self.assertEqual([s["kind"] for s in p["steps"]],
                    ["PRIMITIVE_SCHEMA_INSTANCE","DEFINITION_REWRITE"])
                self.assertEqual(p["steps"][1]["source"],"*1.01")
                self.assertEqual(p["steps"][1]["premise_step_ids"],[1])
                self.assertEqual(p["steps"][0]["substitution"],{"p":"not p"})
                self.assertEqual(p["steps"][-1]["formula"],p["target"])

    def test_formulas_match_historical_transcription(self):
        formulas={p["id"]:[s["formula"] for s in p["steps"]] for p in self.data["proofs"]}
        self.assertEqual(formulas["*2.01"],[
            "((not p or not p) -> not p)","((p -> not p) -> not p)"])
        self.assertEqual(formulas["*2.02"],[
            "(q -> (not p or q))","(q -> (p -> q))"])

    def test_no_independent_or_mechanical_certification(self):
        self.assertEqual(self.data["independent_signoff"],"PENDING")
        for p in self.data["proofs"]:
            self.assertTrue(p["proof_steps_from_source"])
            self.assertFalse(p["mechanical_replay_of_original_rule_system"])
            self.assertFalse(p["independent_review"])


if __name__ == "__main__":
    unittest.main()
