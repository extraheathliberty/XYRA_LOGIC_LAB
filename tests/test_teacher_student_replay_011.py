"""Node 11 deterministic Teacher/Student replay."""
import unittest

from xyra_logic.formal_core import And, Not, Var, Imp
from xyra_logic.proof_lineage import LineagePremise, LineageStep
from xyra_logic.teacher_student import StudentSubmission, TeacherAssignment, assess_submission


class TestTeacherStudentReplay011(unittest.TestCase):
    def setUp(self):
        p, q = Var("P"), Var("Q")
        valid_premises = (LineagePremise("p1", Imp(p, q)), LineagePremise("p2", p))
        valid_steps = (
            LineageStep("d1", Imp(p, q), "premise", ("p1",)),
            LineageStep("d2", p, "premise", ("p2",)),
            LineageStep("d3", q, "imp_elim", ("d1", "d2")),
        )
        converse_steps = (
            LineageStep("d1", Imp(p, q), "premise", ("p1",)),
            LineageStep("d2", q, "premise", ("p2",)),
            LineageStep("d3", p, "imp_elim", ("d1", "d2")),
        )
        atomic = And(p, q)
        self.cases = (
            (TeacherAssignment("R-01", "teacher", "valid"),
             StudentSubmission("R-01", "student", valid_premises, valid_steps, "d3", ("e1",))),
            (TeacherAssignment("R-02", "teacher", "missing evidence"),
             StudentSubmission("R-02", "student", (LineagePremise("p1", p),),
                               (LineageStep("d1", p, "premise", ("p1",)),), "d1", ())),
            (TeacherAssignment("R-03", "teacher", "converse"),
             StudentSubmission("R-03", "student",
                               (LineagePremise("p1", Imp(p, q)), LineagePremise("p2", q)),
                               converse_steps, "d3", ("e3",))),
            (TeacherAssignment("R-04", "teacher", "contradiction"),
             StudentSubmission("R-04", "student",
                               (LineagePremise("p1", p), LineagePremise("p2", Not(p))),
                               (LineageStep("bad", q, "imp_elim", ("p1", "p2")),),
                               "bad", ("e4",))),
            (TeacherAssignment("R-05", "teacher", "atomic"),
             StudentSubmission("R-05", "student", (LineagePremise("p1", atomic),),
                               (LineageStep("d1", atomic, "premise", ("p1",)),
                                LineageStep("d2", p, "and_elim_left", ("d1",))),
                               "d2", ("e5",))),
            (TeacherAssignment("R-06", "teacher", "object identity"),
             StudentSubmission("R-06", "student",
                               (LineagePremise("p1", Var("entity_A.owner_known")),),
                               (LineageStep("d1", Var("entity_A.owner_known"), "premise", ("p1",)),
                                LineageStep("d2", Var("entity_B.owner_known"), "premise", ("d1",))),
                               "d2", ("e6",))),
            (TeacherAssignment("R-07", "teacher", "premature", True, atomic),
             StudentSubmission("R-07", "student", (LineagePremise("p1", p),),
                               (LineageStep("d1", p, "premise", ("p1",)),), "d1", ("e7",))),
            (TeacherAssignment("R-08", "teacher", "uncertainty"),
             StudentSubmission("R-08", "student", (LineagePremise("p1", p),),
                               (LineageStep("d1", p, "premise", ("p1",)),), "d1", ())),
        )

    def test_fifty_replays_match_exactly(self):
        baseline = tuple(assess_submission(assignment, submission)
                         for assignment, submission in self.cases)
        for _ in range(50):
            actual = tuple(assess_submission(assignment, submission)
                           for assignment, submission in self.cases)
            self.assertEqual(actual, baseline)
        self.assertEqual(len(baseline), 8)


if __name__ == "__main__":
    unittest.main()
