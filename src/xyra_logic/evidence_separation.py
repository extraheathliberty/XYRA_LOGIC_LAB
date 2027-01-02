"""Explicit separation between formal validity and evidence support.

Logic records evidence state but does not verify premise truth. Any external
support indication remains attributed to the Evidence System.
"""
from dataclasses import dataclass


class EvidenceSeparationRejected(ValueError):
    """An evidence-separation packet violates its bounded contract."""


EVIDENCE_STATES = frozenset({
    "NOT_SUPPLIED", "IDENTIFIED_NOT_VERIFIED", "EXTERNAL_SUPPORT_REPORTED",
})


@dataclass(frozen=True)
class EvidenceSeparationResult:
    status: str
    formal_valid: bool
    evidence_state: str
    fact_claim: bool
    findings: tuple[str, ...]


def separate_formal_and_evidence(
    formal_valid: bool,
    evidence_ids: tuple[str, ...],
    evidence_state: str = "NOT_SUPPLIED",
) -> EvidenceSeparationResult:
    if type(formal_valid) is not bool:
        raise EvidenceSeparationRejected("formal_status_required")
    if not isinstance(evidence_ids, tuple):
        raise EvidenceSeparationRejected("evidence_ids_must_be_tuple")
    if len(set(evidence_ids)) != len(evidence_ids):
        raise EvidenceSeparationRejected("duplicate_evidence_ids")
    if any(not isinstance(value, str) or not value for value in evidence_ids):
        raise EvidenceSeparationRejected("invalid_evidence_id")
    if evidence_state not in EVIDENCE_STATES:
        raise EvidenceSeparationRejected("unknown_evidence_state")
    if not formal_valid:
        return EvidenceSeparationResult(
            "FORMAL_REJECTED", False, evidence_state, False,
            ("formal_structure_invalid", "evidence_support_not_decisive"),
        )
    if not evidence_ids:
        return EvidenceSeparationResult(
            "REQUEST_EVIDENCE", True, "NOT_SUPPLIED", False,
            ("formal_structure_valid", "premise_support_not_supplied"),
        )
    if evidence_state == "EXTERNAL_SUPPORT_REPORTED":
        return EvidenceSeparationResult(
            "FORMAL_VALID_EXTERNAL_SUPPORT_REPORTED", True, evidence_state, False,
            ("formal_structure_valid", "support_reported_by_evidence_system",
             "logic_did_not_verify_premise_truth"),
        )
    return EvidenceSeparationResult(
        "FORMAL_VALID_EVIDENCE_UNVERIFIED", True, evidence_state, False,
        ("formal_structure_valid", "evidence_identified_but_not_verified"),
    )
