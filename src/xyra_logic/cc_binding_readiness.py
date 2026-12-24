"""Fail-closed preparation record for the Central Control binding.

This module records readiness dependencies only. It does not route requests,
hold keys, authenticate issuers, or admit production authority.
"""
from dataclasses import dataclass


class BindingPreparationRejected(ValueError):
    """A preparation record violates the no-live-binding boundary."""


REQUIRED_DEPENDENCIES = frozenset({
    "canonical_routing_record",
    "governed_capability_registration",
    "admitted_version_binding",
    "agcom_correlation_mapping",
    "separate_key_custody",
    "durable_independent_retention",
    "two_lab_receipts",
})


@dataclass(frozen=True)
class BindingReadiness:
    capability_id: str
    consumer: str
    logic_schema: str
    contract_version: str
    outstanding_dependencies: frozenset[str]
    live_route: bool = False
    production_admitted: bool = False
    assurance_complete: bool = False


def validate_preparation(readiness: BindingReadiness):
    if not isinstance(readiness, BindingReadiness):
        raise BindingPreparationRejected("invalid_readiness_record")
    if readiness.capability_id != "CC-LOGIC-PIPE-003C":
        raise BindingPreparationRejected("wrong_capability_id")
    if readiness.consumer != "ALGORITHM_LAB":
        raise BindingPreparationRejected("wrong_consumer")
    if readiness.logic_schema != "xyra-logic-assurance-v1":
        raise BindingPreparationRejected("wrong_logic_schema")
    if not readiness.contract_version:
        raise BindingPreparationRejected("missing_contract_version")
    if not isinstance(readiness.outstanding_dependencies, frozenset):
        raise BindingPreparationRejected("invalid_dependency_set")
    unknown = readiness.outstanding_dependencies - REQUIRED_DEPENDENCIES
    if unknown:
        raise BindingPreparationRejected("unknown_dependency")
    if readiness.live_route or readiness.production_admitted or readiness.assurance_complete:
        raise BindingPreparationRejected("unauthorized_state_claim")
    if readiness.outstanding_dependencies != REQUIRED_DEPENDENCIES:
        raise BindingPreparationRejected("incomplete_preparation_record")
    return readiness
