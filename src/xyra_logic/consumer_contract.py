"""Versioned consumer-specific reasoning contracts.

These contracts define adapter boundaries only. They do not authenticate
callers, verify premise truth, create routes, or grant action authority.
"""
from dataclasses import dataclass


class ConsumerContractRejected(ValueError):
    """A consumer request or result violates its governed boundary."""


@dataclass(frozen=True)
class ConsumerContract:
    consumer: str
    schema: str
    request_fields: tuple[str, ...]
    result_mode: str
    evidence_owner: str
    formal_authority: str
    action_authorized: bool
    max_evidence_ids: int

    def validate_request_fields(self, fields):
        if tuple(sorted(fields)) != tuple(sorted(self.request_fields)):
            raise ConsumerContractRejected("request_fields_not_admitted")

    def validate_result_boundary(self, status, action_authorized, authenticated):
        if status != self.result_mode:
            raise ConsumerContractRejected("result_mode_not_admitted")
        if action_authorized is not self.action_authorized:
            raise ConsumerContractRejected("action_authority_not_admitted")
        if authenticated is not False:
            raise ConsumerContractRejected("authentication_boundary_changed")


ALGORITHM_LAB_CONTRACT = ConsumerContract(
    consumer="ALGORITHM_LAB",
    schema="xyra-logic-assurance-v1",
    request_fields=(
        "schema", "consumer", "premises", "proposition", "evidence_ids",
    ),
    result_mode="ADVISORY_ONLY",
    evidence_owner="EVIDENCE_SYSTEM",
    formal_authority="FORMAL_VALIDATION_ONLY",
    action_authorized=False,
    max_evidence_ids=64,
)

CONSUMER_CONTRACTS = {"ALGORITHM_LAB": ALGORITHM_LAB_CONTRACT}


def get_consumer_contract(consumer):
    try:
        return CONSUMER_CONTRACTS[consumer]
    except (KeyError, TypeError) as exc:
        raise ConsumerContractRejected("consumer_contract_not_admitted") from exc
