"""003C candidate: bounded offline consumer qualification adapter.
No transport, endpoint, command, live key provisioning or production authority.
Reuse V11 governed request, policy, replay and audit components. The signed
nonce is a local correlation token, NOT proof of an AGCOM correlation binding.
"""
import json
import hashlib
from dataclasses import asdict
from xyra_logic.estate_assurance import SCHEMA, assess_estate_request
from xyra_logic.proof_certificate import decode_formula, encode_formula
from xyra_logic.structural_audit import inspect_formula
from xyra_logic.formal_core import valuations, evaluate
from xyra_logic.governed_adapter import assess_governed_request
from xyra_logic.policy_attestation import AttestedIssuerTrustRegistry
from xyra_logic.durable_audit import DurableAudit
from xyra_logic.durable_replay import DurableReplayGuard
from xyra_logic.replay_guard import SignedRequest

CONSUMER = "ALGORITHM_LAB"
MAX_BYTES = 65536
MAX_VARIABLES = 8

class QualificationRejected(ValueError):
    """No successful advisory result is released on any gate failure."""

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("utf-8")

def _unique(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise QualificationRejected("duplicate_json_key")
        out[k] = v
    return out

def parse_request(raw):
    if type(raw) is not bytes or not raw or len(raw) > MAX_BYTES:
        raise QualificationRejected("request_size_or_type")
    obj = json.loads(raw, object_pairs_hook=_unique)
    if type(obj) is not dict or set(obj) != {"schema", "consumer", "premises", "proposition", "evidence_ids"}:
        raise QualificationRejected("request_fields")
    if obj["schema"] != SCHEMA or obj["consumer"] != CONSUMER:
        raise QualificationRejected("schema_or_consumer")
    if type(obj["premises"]) is not list or type(obj["evidence_ids"]) is not list:
        raise QualificationRejected("invalid_arrays")
    ids = obj["evidence_ids"]
    if len(ids) != len(obj["premises"]) or len(ids) > 64 or any(type(i) is not str or not i or len(i)>256 for i in ids):
        raise QualificationRejected("evidence_cardinality_or_id")
    if len(set(ids)) != len(ids):
        raise QualificationRejected("duplicate_evidence")
    premises = tuple(decode_formula(p) for p in obj["premises"])
    proposition = decode_formula(obj["proposition"])
    names = set()
    for f in (*premises, proposition):
        names.update(inspect_formula(f, max_nodes=256, max_depth=32))
    if len(names) > MAX_VARIABLES:
        raise QualificationRejected("independent_replay_budget")
    if [encode_formula(p) for p in premises] != obj["premises"] or encode_formula(proposition) != obj["proposition"]:
        raise QualificationRejected("formula_encoding")
    if canonical(obj) != raw:
        raise QualificationRejected("noncanonical_request")
    return premises, proposition, tuple(ids)

def replay(premises, proposition):
    """Independent exhaustive path versus the existing bitset assessment."""
    supported = opposed = False
    for a in valuations((*premises, proposition)):
        if all(evaluate(p, a) for p in premises):
            if evaluate(proposition, a):
                supported = True
            else:
                opposed = True
    if not supported and not opposed:
        return "BLOCKED_CONTRADICTION"
    if supported and not opposed:
        return "SUPPORTED"
    if opposed and not supported:
        return "REFUTED"
    return "UNDETERMINED"

def qualify(raw, envelopes, sources, signed, correlation, keyring, guard, registry, audit, now):
    """Return serialized, unmodified governed advisory only after retention.
    Expected deployment binding and attestor/key custody remain outside this
    candidate. Caller must not treat fixture trust as institutional trust.
    """
    try:
        if not isinstance(registry, AttestedIssuerTrustRegistry) or not isinstance(guard, DurableReplayGuard) or not isinstance(audit, DurableAudit):
            raise QualificationRejected("required_governance_or_retention")
        if not isinstance(signed, SignedRequest) or type(correlation) is not str or not correlation or signed.nonce != correlation:
            raise QualificationRejected("correlation_mismatch")
        premises, proposition, ids = parse_request(raw)
        if not isinstance(envelopes, (list, tuple)) or not isinstance(sources, (list, tuple)) or len(envelopes)!=len(ids) or len(sources)!=len(ids):
            raise QualificationRejected("evidence_cardinality")
        if tuple(e.evidence_id for e in envelopes) != ids:
            raise QualificationRejected("evidence_order_or_id")
        if any(type(s) is not bytes or len(s)>MAX_BYTES for s in sources):
            raise QualificationRejected("source_size_or_type")
        result = assess_governed_request(CONSUMER, premises, proposition, envelopes,
                                         sources, signed, keyring, guard, registry, now)
        if result.status != "ADVISORY_ONLY" or result.assurance is None or result.action_authorized is not False:
            raise QualificationRejected(result.reason)
        a = result.assurance
        if a.action_authorized is not False or a.consumer != CONSUMER or a.schema != SCHEMA:
            raise QualificationRejected("unexpected_result_authority_or_identity")
        if a.request_digest != hashlib.sha256(raw).hexdigest():
            raise QualificationRejected("request_digest_mismatch")
        if a.verdict != replay(premises, proposition):
            raise QualificationRejected("independent_replay_disagreement")
        if a.verdict in ("UNDETERMINED", "REFUTED"):
            cm = a.countermodel
            if not isinstance(cm, dict) or not all(evaluate(p, cm) for p in premises) or evaluate(proposition, cm):
                raise QualificationRejected("countermodel_invalid")
        result_bytes = canonical(asdict(result))
        # Keep exact returned bytes as UTF-8 text within an existing audit subject.
        record = canonical({"correlation": correlation, "issuer": signed.issuer,
                            "request_sha256": hashlib.sha256(raw).hexdigest(),
                            "signed_request_digest": signed.request_digest,
                            "request": raw.decode("utf-8"),
                            "signed_request": asdict(signed),
                            "evidence": [{"id": e.evidence_id, "issuer": e.issuer,
                                          "source_digest": e.source_digest,
                                          "issued_at": e.issued_at,
                                          "signature": e.signature} for e in envelopes],
                            "result_sha256": hashlib.sha256(result_bytes).hexdigest(),
                            "result": result_bytes.decode("utf-8")}).decode("utf-8")
        audit.append("003C_ADVISORY_RESULT", record)
        return result_bytes
    except QualificationRejected:
        raise
    except Exception as exc:
        raise QualificationRejected("malformed_or_internal_failure") from exc
