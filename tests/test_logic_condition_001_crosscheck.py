"""Non-agent, bounded cross-check of condition diagnostic and historical provenance.

The oracle is intentionally written separately from the production diagnostic.
It provides test diversity, not an independent Human Committee assurance sign-off.
"""
import json
import pathlib
import unittest
from itertools import product

from xyra_logic.condition_diagnostic import diagnose_conditions


ROOT = pathlib.Path(__file__).resolve().parents[1]
STATES = ("SATISFIED", "NOT_SATISFIED", "UNKNOWN")


def independent_reference(necessary, sufficient, blocker):
    # Independently stated three-value decision table for a single condition
    # of each type. No inference about factual truth or source reliability.
    if blocker == "SATISFIED" or necessary == "NOT_SATISFIED":
        return "NO"
    if blocker == "UNKNOWN" or necessary == "UNKNOWN":
        return "ABSTAIN"
    if sufficient == "SATISFIED":
        return "YES"
    return "ABSTAIN"


class ConditionHistoricalAndOracleTests(unittest.TestCase):
    def test_all_27_three_value_assignments(self):
        for n, s, b in product(STATES, repeat=3):
            with self.subTest(necessary=n, sufficient=s, blocker=b):
                request = {
                    "necessary_conditions": [{"id": "N", "state": n}],
                    "sufficient_conditions": [{"id": "S", "state": s}],
                    "blocking_conditions": [{"id": "B", "state": b}],
                }
                result = diagnose_conditions(request)
                self.assertEqual(result["outcome"], independent_reference(n, s, b))
                self.assertFalse(result["institutional_decision"])
                self.assertFalse(result["production_admission"])

    def test_preserved_all8_artifacts_cannot_supply_missing_condition_states(self):
        # This test deliberately does NOT infer facts from rationale or rejudge
        # preserved historical NO votes. It checks the missing-data gate.
        for i in range(1, 9):
            runtime = f"AIR_{i:03d}"
            path = ROOT / "fixtures" / "logai_1_2" / f"air_{i:03d}.json"
            record = json.loads(path.read_text(encoding="utf-8"))
            with self.subTest(runtime=runtime):
                self.assertEqual(record["runtime_service"], runtime)
                self.assertEqual(
                    record["source_qualification"], "ALL8-PROPOSITION-FIDELITY-002"
                )
                self.assertEqual(record["choice"], "NO")
                self.assertFalse(record["institutional_decision"])
                self.assertNotIn("criterion_analysis", record)
                result = diagnose_conditions({
                    "necessary_conditions": [],
                    "sufficient_conditions": [],
                    "blocking_conditions": [],
                })
                self.assertEqual(result["outcome"], "ABSTAIN")
                self.assertEqual(result["reason"], "SUFFICIENCY_NOT_ESTABLISHED")
                self.assertFalse(result["executive_vote_changed"])


if __name__ == "__main__":
    unittest.main()
