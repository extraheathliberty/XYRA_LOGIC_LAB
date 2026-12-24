"""Fail-closed bidirectional integration receipt contract.

This module validates paired receipts only. It does not perform transport,
authentication, key provisioning, or live institutional qualification.
"""
from dataclasses import dataclass


class IntegrationRejected(ValueError):
    """A paired integration receipt cannot be admitted."""


RECEIPT_PROVENANCE = frozenset({
    "REAL_LIVE_VERIFIED", "SYNTHETIC_FIXTURE", "UNVERIFIED",
})
DIRECTIONS = frozenset({"ALGO_TO_LOGIC", "LOGIC_TO_ALGO"})


@dataclass(frozen=True)
class IntegrationReceipt:
    direction: str
    correlation_id: str
    request_digest: str
    result_digest: str
    sender: str
    receiver: str
    status: str
    provenance_class: str
    live_binding: bool
    retained: bool
    unmodified_result: bool = False


@dataclass(frozen=True)
class BidirectionalQualification:
    correlation_id: str
    request_digest: str
    result_digest: str


def validate_receipt_shape(receipt: IntegrationReceipt):
    if not isinstance(receipt, IntegrationReceipt):
        raise IntegrationRejected("invalid_receipt")
    for field in ("correlation_id", "request_digest", "result_digest", "sender", "receiver"):
        if not isinstance(getattr(receipt, field), str) or not getattr(receipt, field):
            raise IntegrationRejected("missing_receipt_field")
    if receipt.direction not in DIRECTIONS:
        raise IntegrationRejected("invalid_direction")
    if receipt.status != "RECEIVED":
        raise IntegrationRejected("receipt_not_received")
    if receipt.provenance_class not in RECEIPT_PROVENANCE:
        raise IntegrationRejected("unknown_receipt_provenance")
    return receipt


def qualify_bidirectional_pair(outbound: IntegrationReceipt, inbound: IntegrationReceipt):
    validate_receipt_shape(outbound)
    validate_receipt_shape(inbound)
    if outbound.direction != "ALGO_TO_LOGIC" or inbound.direction != "LOGIC_TO_ALGO":
        raise IntegrationRejected("direction_pair_mismatch")
    if outbound.correlation_id != inbound.correlation_id:
        raise IntegrationRejected("correlation_mismatch")
    if outbound.request_digest != inbound.request_digest:
        raise IntegrationRejected("request_digest_mismatch")
    if outbound.result_digest != inbound.result_digest:
        raise IntegrationRejected("result_digest_mismatch")
    if not outbound.live_binding or not inbound.live_binding:
        raise IntegrationRejected("live_binding_required")
    if not outbound.retained or not inbound.retained:
        raise IntegrationRejected("paired_retention_required")
    if not inbound.unmodified_result:
        raise IntegrationRejected("unmodified_result_required")
    if outbound.provenance_class != "REAL_LIVE_VERIFIED" or inbound.provenance_class != "REAL_LIVE_VERIFIED":
        raise IntegrationRejected("real_live_provenance_required")
    return BidirectionalQualification(
        outbound.correlation_id, outbound.request_digest, outbound.result_digest
    )
