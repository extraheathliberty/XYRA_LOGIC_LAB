"""Bounded Teacher/Student reasoning test harness.

The teacher defines a formal task; the student submits a reasoning object.
Logic evaluates formal structure and identifies evidence requests. It does
not certify premise truth, learning causation, or educational success.
"""
from dataclasses import dataclass

from xyra_logic.proof_lineage import LineageRejected, LineageStep, validate_lineage


class TeacherStudentRejected(ValueError):
    """The teacher/student packet violates its bounded test contract."""


@dataclass(frozen=True)
class TeacherAssignment:
    assignment_id: str
    teacher_id: str
    prompt: str
    required_evidence: bool = True
    required_conclusion: object | None = None


@dataclass(frozen=True)
class StudentSubmission:
    assignment_id: str
    student_id: str
    premises: tuple
    steps: tuple[LineageStep, ...]
    conclusion_id: str
    evidence_ids: tuple[str, ...] = ()


@dataclass(frozen=True)
class TeacherStudentResult:
    status: str
    formal_valid: bool
    evidence_requested: bool
    findings: tuple[str, ...]


def assess_submission(assignment: TeacherAssignment, submission: StudentSubmission):
    if not isinstance(assignment, TeacherAssignment) or not isinstance(submission, StudentSubmission):
        raise TeacherStudentRejected("invalid_teacher_student_packet")
    if assignment.assignment_id != submission.assignment_id:
        raise TeacherStudentRejected("assignment_mismatch")
    if not assignment.teacher_id or not submission.student_id:
        raise TeacherStudentRejected("identity_required")
    try:
        validate_lineage(submission.premises, submission.steps, submission.conclusion_id)
    except LineageRejected as exc:
        return TeacherStudentResult(
            "FAIL_FORMAL", False, False, (str(exc),)
        )
    if assignment.required_conclusion is not None and submission.steps[-1].formula != assignment.required_conclusion:
        return TeacherStudentResult(
            "INCOMPLETE_REASONING", True, False,
            ("formal_structure_valid", "required_conclusion_not_established"),
        )
    if assignment.required_evidence and not submission.evidence_ids:
        return TeacherStudentResult(
            "REQUEST_EVIDENCE", True, True,
            ("formal_structure_valid", "premise_support_not_supplied"),
        )
    return TeacherStudentResult(
        "PASS_WITH_FINDINGS", True, False,
        ("formal_structure_valid", "premise_truth_not_verified"),
    )
