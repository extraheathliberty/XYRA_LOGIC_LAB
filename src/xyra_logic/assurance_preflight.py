"""Pre-assurance readiness inventory.

This module prepares an assurance package without starting assurance. It
cannot appoint an attestor, accept trust roots, or declare qualification.
"""
from dataclasses import dataclass


REQUIRED_ARTIFACTS = frozenset({
    "gate_09_closeout",
    "proof_lineage_receipts",
    "consumer_contract_receipts",
    "real_algo_corpus_receipts",
    "central_control_binding_receipts",
    "bidirectional_transport_receipts",
    "security_boundary_review",
})


class AssurancePreflightRejected(ValueError):
    """The pre-assurance inventory contains an invalid authority claim."""


@dataclass(frozen=True)
class AssurancePreflight:
    present_artifacts: frozenset[str]
    missing_artifacts: frozenset[str]
    status: str
    assurance_started: bool = False
    attestor_appointed: bool = False


def prepare_preflight(present_artifacts=frozenset(), assurance_started=False, attestor_appointed=False):
    if not isinstance(present_artifacts, frozenset):
        raise AssurancePreflightRejected("invalid_artifact_inventory")
    unknown = present_artifacts - REQUIRED_ARTIFACTS
    if unknown:
        raise AssurancePreflightRejected("unknown_assurance_artifact")
    if assurance_started or attestor_appointed:
        raise AssurancePreflightRejected("assurance_boundary_breached")
    missing = REQUIRED_ARTIFACTS - present_artifacts
    status = "NOT_READY" if missing else "READY_FOR_HUMAN_AUTHORIZATION"
    return AssurancePreflight(present_artifacts, missing, status)
