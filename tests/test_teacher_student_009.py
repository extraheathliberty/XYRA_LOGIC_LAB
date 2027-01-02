"""Teacher/Student reasoning harness tests."""
import unittest

from xyra_logic.formal_core import Not, Var, Imp
from xyra_logic.proof_lineage import LineagePremise, LineageStep
from xyra_logic.teacher_student import (
    StudentSubmission, TeacherAssignment, TeacherStudentRejected,
    assess_submission,
)


class TestTeacherStudent009(unittest.TestCase):
    def setUp(self):
        self.p = Var("P")
        self.q = Var("Q")
        self.assignment = TeacherAssignment(
            "TS-001", "teacher-001", "Demonstrate whether P entails Q."
        )
        self.premises = (
            LineagePremise("p1", Imp(self.p, self.q)),
            LineagePremise("p2", self.p),
        )

    def submission(self, evidence=("evidence-001",), steps=None):
        steps = steps or (
            LineageStep("d1", Imp(self.p, self.q), "premise", ("p1",)),
            LineageStep("d2", self.p, "premise", ("p2",)),
            LineageStep("d3", self.q, "imp_elim", ("d1", "d2")),
        )
        return StudentSubmission(
            "TS-001", "student-001", self.premises, steps, "d3", evidence
        )

    def test_valid_reasoning_with_evidence(self):
        result = assess_submission(self.assignment, self.submission())
        self.assertEqual(result.status, "PASS_WITH_FINDINGS")
        self.assertTrue(result.formal_valid)
        self.assertIn("premise_truth_not_verified", result.findings)

    def test_valid_reasoning_requests_missing_evidence(self):
        result = assess_submission(self.assignment, self.submission(evidence=()))
        self.assertEqual(result.status, "REQUEST_EVIDENCE")
        self.assertTrue(result.formal_valid)
        self.assertTrue(result.evidence_requested)

    def test_unsupported_converse_fails_formal_check(self):
        premises = (
            LineagePremise("p1", Imp(self.p, self.q)),
            LineagePremise("p2", self.q),
        )
        submission = StudentSubmission(
            "TS-001", "student-001", premises,
            (LineageStep("d1", Imp(self.p, self.q), "premise", ("p1",)),
             LineageStep("d2", self.q, "premise", ("p2",)),
             LineageStep("d3", self.p, "imp_elim", ("d1", "d2"))),
            "d3", ("evidence-001",)
        )
        result = assess_submission(self.assignment, submission)
        self.assertEqual(result.status, "FAIL_FORMAL")
        self.assertFalse(result.formal_valid)

    def test_contradictory_premises_fail_without_valid_derivation(self):
        premises = (LineagePremise("p1", self.p), LineagePremise("p2", Not(self.p)))
        submission = StudentSubmission(
            "TS-001", "student-001", premises,
            (LineageStep("bad", self.q, "imp_elim", ("p1", "p2")),),
            "bad", ("evidence-001",)
        )
        result = assess_submission(self.assignment, submission)
        self.assertEqual(result.status, "FAIL_FORMAL")

    def test_assignment_mismatch_rejected(self):
        submission = self.submission()
        with self.assertRaisesRegex(TeacherStudentRejected, "assignment_mismatch"):
            assess_submission(TeacherAssignment("TS-002", "teacher-001", "Other"), submission)


if __name__ == "__main__":
    unittest.main()
