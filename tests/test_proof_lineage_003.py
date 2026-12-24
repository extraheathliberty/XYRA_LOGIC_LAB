"""Focused Layer 2 premise/proof lineage tests."""
import unittest

from xyra_logic.formal_core import Var, Imp
from xyra_logic.proof_lineage import (
    LineagePremise, LineageRejected, LineageStep, validate_lineage,
)


class TestProofLineage003(unittest.TestCase):
    def setUp(self):
        self.p = Var("P")
        self.q = Var("Q")
        self.premises = (
            LineagePremise("p1", Imp(self.p, self.q)),
            LineagePremise("p2", self.p),
        )

    def test_accepts_bound_modus_ponens_lineage(self):
        result = validate_lineage(
            self.premises,
            (
                LineageStep("d1", Imp(self.p, self.q), "premise", ("p1",)),
                LineageStep("d2", self.p, "premise", ("p2",)),
                LineageStep("d3", self.q, "imp_elim", ("d1", "d2")),
            ),
            "d3",
        )
        self.assertEqual(result.conclusion_id, "d3")
        self.assertEqual(result.validated_ids, ("p1", "p2", "d1", "d2", "d3"))

    def test_rejects_unknown_or_forward_reference(self):
        with self.assertRaisesRegex(LineageRejected, "unknown_or_forward_reference"):
            validate_lineage(
                self.premises,
                (LineageStep("d3", self.q, "imp_elim", ("d4", "p2")),
                 LineageStep("d4", Imp(self.p, self.q), "premise", ("p1",))),
                "d3",
            )

    def test_rejects_duplicate_identifier(self):
        with self.assertRaisesRegex(LineageRejected, "duplicate_identifier"):
            validate_lineage(
                self.premises,
                (LineageStep("p1", self.p, "premise", ("p2",)),),
                "p1",
            )

    def test_rejects_invalid_step_before_registry_admission(self):
        with self.assertRaisesRegex(LineageRejected, "invalid_derivation"):
            validate_lineage(
                self.premises,
                (LineageStep("bad", self.p, "imp_elim", ("p1", "p2")),),
                "bad",
            )

    def test_rejects_reuse_of_failed_output(self):
        with self.assertRaisesRegex(LineageRejected, "invalid_derivation"):
            validate_lineage(
                self.premises,
                (LineageStep("bad", self.p, "imp_elim", ("p1", "p2")),
                 LineageStep("later", self.q, "premise", ("bad",))),
                "later",
            )

    def test_rejects_wrong_premise_binding(self):
        with self.assertRaisesRegex(LineageRejected, "premise_binding_failed"):
            validate_lineage(
                self.premises,
                (LineageStep("d1", self.p, "premise", ("p1",)),),
                "d1",
            )

    def test_rejects_nonfinal_claim(self):
        with self.assertRaisesRegex(LineageRejected, "conclusion_not_last_step"):
            validate_lineage(
                self.premises,
                (LineageStep("d1", self.p, "premise", ("p2",)),
                 LineageStep("d2", self.q, "premise", ("p2",))),
                "d1",
            )


if __name__ == "__main__":
    unittest.main()
