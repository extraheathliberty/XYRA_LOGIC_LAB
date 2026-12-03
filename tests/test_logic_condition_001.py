"""Diagnostics run without Executive, Runtime or AGCOM access."""
import unittest
from xyra_logic.condition_diagnostic import (
    ConditionDiagnosticError, diagnose_conditions,
)


def packet(necessary=None, sufficient=None, blockers=None):
    return {
        "necessary_conditions": necessary or [],
        "sufficient_conditions": sufficient or [],
        "blocking_conditions": blockers or [],
    }


def c(identifier, state):
    return {"id": identifier, "state": state}


class ConditionDiagnosticTests(unittest.TestCase):
    def assert_result(self, p, expected, reason):
        first = diagnose_conditions(p)
        self.assertEqual(first["outcome"], expected)
        self.assertEqual(first["reason"], reason)
        self.assertEqual(first, diagnose_conditions(p))
        self.assertFalse(first["executive_vote_changed"])
        self.assertFalse(first["institutional_decision"])
        self.assertFalse(first["authority_expansion"])
        self.assertFalse(first["production_admission"])

    def test_satisfied_necessary_alone_is_not_sufficient(self):
        self.assert_result(packet(necessary=[c("N", "SATISFIED")]),
                           "ABSTAIN", "SUFFICIENCY_NOT_ESTABLISHED")

    def test_unknown_necessary_prevents_yes_despite_sufficient_claim(self):
        self.assert_result(packet(necessary=[c("N", "UNKNOWN")],
                                  sufficient=[c("S", "SATISFIED")]),
                           "ABSTAIN", "CURRENT_CONDITION_UNRESOLVED")

    def test_blocker_overrides_sufficiency(self):
        self.assert_result(packet(necessary=[c("N", "SATISFIED")],
                                  sufficient=[c("S", "SATISFIED")],
                                  blockers=[c("B", "SATISFIED")]),
                           "NO", "CURRENT_BLOCKER_ESTABLISHED")

    def test_failed_necessary_establishes_no(self):
        self.assert_result(packet(necessary=[c("N", "NOT_SATISFIED")]),
                           "NO", "NECESSARY_CONDITION_FAILED")

    def test_known_clear_conditions_with_sufficient_claim(self):
        self.assert_result(packet(necessary=[c("N", "SATISFIED")],
                                  sufficient=[c("S", "SATISFIED")],
                                  blockers=[c("B", "NOT_SATISFIED")]),
                           "YES", "SUFFICIENT_CONDITION_ESTABLISHED")

    def test_unknown_blocker_prevents_yes(self):
        self.assert_result(packet(sufficient=[c("S", "SATISFIED")],
                                  blockers=[c("B", "UNKNOWN")]),
                           "ABSTAIN", "CURRENT_CONDITION_UNRESOLVED")

    def test_false_sufficient_does_not_establish_no(self):
        self.assert_result(packet(sufficient=[c("S", "NOT_SATISFIED")]),
                           "ABSTAIN", "SUFFICIENCY_NOT_ESTABLISHED")

    def test_no_conditions_is_not_yes(self):
        self.assert_result(packet(), "ABSTAIN", "SUFFICIENCY_NOT_ESTABLISHED")

    def test_conflicting_condition_states_are_indeterminate(self):
        result = diagnose_conditions(packet(
            necessary=[c("N", "SATISFIED"), c("N", "NOT_SATISFIED")]))
        self.assertEqual(result["outcome"], "INDETERMINATE")
        self.assertEqual(result["conflicting_condition_ids"], ["N"])

    def test_malformed_or_implicit_states_fail_closed(self):
        for bad in (None, [], packet(necessary=[c("N", "PASS")]),
                    packet(necessary=["N"]), {"necessary_conditions": []}):
            with self.subTest(bad=bad):
                with self.assertRaises(ConditionDiagnosticError):
                    diagnose_conditions(bad)


if __name__ == "__main__":
    unittest.main()
