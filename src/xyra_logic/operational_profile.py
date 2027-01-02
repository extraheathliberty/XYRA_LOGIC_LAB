"""Design-only operational consumer profiles for future AI/SULM use.

Profiles are inactive until independent assurance and Human Committee
authorization exist. This module does not invoke an agent or grant authority.
"""
from dataclasses import dataclass


ALLOWED_OPERATIONS = frozenset({
    "REQUEST_FORMAL_VALIDATION",
    "RECEIVE_ADVISORY_RESULT",
    "ESCALATE_UNCERTAINTY",
})
FORBIDDEN_OPERATIONS = frozenset({
    "EXECUTE_COMMAND",
    "AUTHORIZE_ACTION",
    "VERIFY_PREMISE_TRUTH",
})


class OperationalProfileRejected(ValueError):
    """An operational profile violates the inactive boundary."""


@dataclass(frozen=True)
class OperationalConsumerProfile:
    agent_id: str
    consumer: str
    role: str
    operations: frozenset[str]
    escalation_target: str
    assurance_accepted: bool = False
    human_authorized: bool = False
    active: bool = False


def prepare_profile(agent_id, consumer, role, operations, escalation_target):
    if not all(isinstance(value, str) and value for value in
               (agent_id, consumer, role, escalation_target)):
        raise OperationalProfileRejected("profile_identity_required")
    if not isinstance(operations, frozenset) or not operations:
        raise OperationalProfileRejected("operations_required")
    if operations - ALLOWED_OPERATIONS:
        raise OperationalProfileRejected("operation_not_admitted")
    if operations & FORBIDDEN_OPERATIONS:
        raise OperationalProfileRejected("forbidden_operation")
    return OperationalConsumerProfile(
        agent_id, consumer, role, operations, escalation_target
    )


def activate_profile(profile: OperationalConsumerProfile):
    if not isinstance(profile, OperationalConsumerProfile):
        raise OperationalProfileRejected("invalid_profile")
    if not profile.assurance_accepted or not profile.human_authorized:
        raise OperationalProfileRejected("assurance_and_human_authorization_required")
    return OperationalConsumerProfile(
        **{**profile.__dict__, "active": True}
    )
