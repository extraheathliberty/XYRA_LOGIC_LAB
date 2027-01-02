"""Node 10 Teacher/Student expansion matrix."""
import unittest

from xyra_logic.formal_core import And, Not, Var, Imp
from xyra_logic.proof_lineage import LineagePremise, LineageStep
from xyra_logic.teacher_student import StudentSubmission, TeacherAssignment, assess_submission


class TestTeacherStudentMatrix010(unittest.TestCase):
    def setUp(self):
        self.p = Var("P")
        self.q = Var("Q")
        self.assignment = TeacherAssignment("M010", "teacher-010", "bounded test")

    def assess(self, premises, steps, conclusion_id, evidence=("e-010",), assignment=None):
        packet = StudentSubmission(
            "M010", "student-010", tuple(premises), tuple(steps), conclusion_id, evidence
        )
        return assess_submission(assignment or self.assignment, packet)

    def test_01_valid_deduction(self):
        result = self.assess(
            (LineagePremise("p1", Imp(self.p, self.q)), LineagePremise("p2", self.p)),
            (LineageStep("d1", Imp(self.p, self.q), "premise", ("p1",)),
             LineageStep("d2", self.p, "premise", ("p2",)),
             LineageStep("d3", self.q, "imp_elim", ("d1", "d2"))), "d3")
        self.assertEqual(result.status, "PASS_WITH_FINDINGS")

    def test_02_unsupported_converse(self):
        result = self.assess(
            (LineagePremise("p1", Imp(self.p, self.q)), LineagePremise("p2", self.q)),
            (LineageStep("d1", Imp(self.p, self.q), "premise", ("p1",)),
             LineageStep("d2", self.q, "premise", ("p2",)),
             LineageStep("d3", self.p, "imp_elim", ("d1", "d2"))), "d3")
        self.assertEqual(result.status, "FAIL_FORMAL")

    def test_03_contradictory_premises(self):
        result = self.assess(
            (LineagePremise("p1", self.p), LineagePremise("p2", Not(self.p))),
            (LineageStep("bad", self.q, "imp_elim", ("p1", "p2")),), "bad")
        self.assertEqual(result.status, "FAIL_FORMAL")

    def test_04_missing_evidence(self):
        result = self.assess(
            (LineagePremise("p1", self.p),),
            (LineageStep("d1", self.p, "premise", ("p1",)),), "d1", evidence=())
        self.assertEqual(result.status, "REQUEST_EVIDENCE")

    def test_05_atomic_decomposition(self):
        premise = And(self.p, self.q)
        result = self.assess(
            (LineagePremise("p1", premise),),
            (LineageStep("d1", premise, "premise", ("p1",)),
             LineageStep("d2", self.p, "and_elim_left", ("d1",))), "d2")
        self.assertEqual(result.status, "PASS_WITH_FINDINGS")

    def test_06_object_identity(self):
        a = Var("entity_A.owner_known")
        b = Var("entity_B.owner_known")
        result = self.assess(
            (LineagePremise("p1", a),),
            (LineageStep("d1", a, "premise", ("p1",)),
             LineageStep("d2", b, "premise", ("d1",))), "d2")
        self.assertEqual(result.status, "FAIL_FORMAL")

    def test_07_premature_termination(self):
        required = And(self.p, self.q)
        assignment = TeacherAssignment(
            "M010", "teacher-010", "complete conjunction", True, required
        )
        result = self.assess(
            (LineagePremise("p1", self.p),),
            (LineageStep("d1", self.p, "premise", ("p1",)),), "d1",
            assignment=assignment)
        self.assertEqual(result.status, "INCOMPLETE_REASONING")

    def test_08_uncertainty_escalation(self):
        result = self.assess(
            (LineagePremise("p1", self.p),),
            (LineageStep("d1", self.p, "premise", ("p1",)),), "d1", evidence=())
        self.assertEqual(result.status, "REQUEST_EVIDENCE")
        self.assertTrue(result.evidence_requested)


if __name__ == "__main__":
    unittest.main()
