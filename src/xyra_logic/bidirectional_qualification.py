"""Fail-closed, offline paired-receipt preparation.

Matching metadata and matching bytes do not authenticate institutional
issuers or prove durable retention. Live qualification stays closed until
an authorized independent verification path exists.
"""
from dataclasses import dataclass
from hashlib import sha256
import re


class IntegrationRejected(ValueError):
    """A paired integration receipt cannot be admitted."""


RECEIPT_PROVENANCE = frozenset({
    "REAL_LIVE_VERIFIED", "SYNTHETIC_FIXTURE", "UNVERIFIED",
})
DIRECTIONS = frozenset({"ALGO_TO_LOGIC", "LOGIC_TO_ALGO"})
PARTICIPANTS = {
    "ALGO_TO_LOGIC": ("ALGORITHM_LAB", "LOGIC_LAB"),
    "LOGIC_TO_ALGO": ("LOGIC_LAB", "ALGORITHM_LAB"),
}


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
class StagedBidirectionalPair:
    """Local byte and metadata consistency only; not institutional evidence."""
    correlation_id: str
    request_digest: str
    result_digest: str


@dataclass(frozen=True)
class BidirectionalQualification:
    """Reserved result type; not emitted by the held qualification gate."""
    correlation_id: str
    request_digest: str
    result_digest: str


def validate_receipt_shape(receipt: IntegrationReceipt):
    if type(receipt) is not IntegrationReceipt:
        raise IntegrationRejected("invalid_receipt")
    for field in ("correlation_id", "request_digest", "result_digest", "sender", "receiver"):
        value = getattr(receipt, field)
        if type(value) is not str or not value.strip():
            raise IntegrationRejected("missing_receipt_field")
    for field in ("request_digest", "result_digest"):
        if not re.fullmatch(r"[0-9a-f]{64}", getattr(receipt, field)):
            raise IntegrationRejected("invalid_sha256_digest")
    if type(receipt.direction) is not str or receipt.direction not in DIRECTIONS:
        raise IntegrationRejected("invalid_direction")
    if (receipt.sender, receipt.receiver) != PARTICIPANTS[receipt.direction]:
        raise IntegrationRejected("participant_mismatch")
    if type(receipt.status) is not str or receipt.status != "RECEIVED":
        raise IntegrationRejected("receipt_not_received")
    if type(receipt.provenance_class) is not str or receipt.provenance_class not in RECEIPT_PROVENANCE:
        raise IntegrationRejected("unknown_receipt_provenance")
    for field in ("live_binding", "retained", "unmodified_result"):
        if type(getattr(receipt, field)) is not bool:
            raise IntegrationRejected("invalid_receipt_flag")
    return receipt


def _validate_pair_metadata(outbound, inbound):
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
    if not inbound.unmodified_result:
        raise IntegrationRejected("unmodified_result_required")


def stage_bidirectional_pair(outbound, inbound, *, sent_request, received_request,
                             logic_result, returned_result):
    """Check four provided byte copies against the paired declared digests.

    Does not inspect evidence semantics, verify source custody, retain data,
    authenticate flags, or establish transport. Matching hashes are necessary
    but not sufficient for institutional qualification.
    """
    _validate_pair_metadata(outbound, inbound)
    if any(type(raw) is not bytes or not raw for raw in (
        sent_request, received_request, logic_result, returned_result
    )):
        raise IntegrationRejected("invalid_receipt_bytes")
    if sent_request != received_request:
        raise IntegrationRejected("request_bytes_mismatch")
    if logic_result != returned_result:
        raise IntegrationRejected("result_bytes_mismatch")
    if sha256(sent_request).hexdigest() != outbound.request_digest:
        raise IntegrationRejected("request_digest_not_bound_to_bytes")
    if sha256(logic_result).hexdigest() != outbound.result_digest:
        raise IntegrationRejected("result_digest_not_bound_to_bytes")
    return StagedBidirectionalPair(outbound.correlation_id, outbound.request_digest,
                                  outbound.result_digest)


def qualify_bidirectional_pair(outbound: IntegrationReceipt, inbound: IntegrationReceipt):
    """Live qualification is held, including for apparently complete claims."""
    _validate_pair_metadata(outbound, inbound)
    if not outbound.live_binding or not inbound.live_binding:
        raise IntegrationRejected("live_binding_required")
    if not outbound.retained or not inbound.retained:
        raise IntegrationRejected("paired_retention_required")
    if outbound.provenance_class != "REAL_LIVE_VERIFIED" or inbound.provenance_class != "REAL_LIVE_VERIFIED":
        raise IntegrationRejected("real_live_provenance_required")
    raise IntegrationRejected("independent_transport_verification_required")
