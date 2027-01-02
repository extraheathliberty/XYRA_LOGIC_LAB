# CC-LOGIC-PIPE-003C — Node 15: bidirectional receipt preparation

Date: 2027-01-01 (Toronto)
Disposition: PREPARATION COMPLETE / LIVE TRANSPORT AND QUALIFICATION BLOCKED
Parent: Node 14 reconciliation, 02be706eb07baa4c0c1d8d5241f397372921eb28.
Authority: 2026-12-23 Committee decision seal, 4–0, DBH. Pre-assurance preparation only.

## 1. Confirmed weakness and corrective scope

The previous BIDIR-006 qualifier returned BidirectionalQualification when caller-created receipts supplied matching metadata and asserted REAL_LIVE_VERIFIED, live_binding=True, retained=True and unmodified_result=True. No actual data bytes or independent institutional verification were required. The negative control executed the exact parent module locally with fabricated receipts and obtained that result type. This is a reproducible candidate defect, not evidence of a deployed exploit.

Node 15 supersedes that admission behavior on the existing candidate branch. Retain the historical architecture record and its receipt contract; the corrected code is controlling for this candidate.

- Validate exact receipt field types, lower-case SHA-256 hex format, declared direction and participant labels, matching correlation and digest metadata.
- Stage four supplied byte copies (sent request, received request, Logic original result, returned result). All must be nonempty bytes; both request copies and both result copies must match byte for byte. Recompute SHA-256 over originals and compare with matching declared digests.
- Return a distinct StagedBidirectionalPair, never a live qualification object. A caller's byte copies, identity strings, retention claims and provenance labels remain untrusted; staging does not verify formal payload semantics, actual transport or custody.
- The existing qualify_bidirectional_pair entrypoint preserves negative checks but always rejects any apparently complete real-labelled pair with independent_transport_verification_required. Reserved BidirectionalQualification type retained for API continuity; constructing a Python object is not trusted evidence.
- No new route, authentication implementation, keys, institutional identity, evidence retention system or transport. The byte checker is local and does not resolve Node 14 schema or routing limitations.

## 2. Test evidence

Exact previous source and revised module/test definitions executed in an isolated Python process. Baseline fabricated pair was accepted. Revised focused suite passed 21/21 locally (20 negative-control test methods and one successful staging method; several methods include subtests, including staged real-labelled pair followed by qualification rejection). Coverage: self-declared live label, synthetic/unverified claims, participant substitution, wrong direction, correlation mismatch, invalid digest encoding, wrong field types, missing retention, status, mismatching digests, mutation despite matching claimed digests, false matching digest strings, wrong byte types and empty bytes. No source service or network involved. Repository CI to provide the final committed-source regression receipt.

## 3. Future governed exchange — requirements, not implemented transport

| Point | Required durable evidence |
|---|---|
| Algorithm Lab outbound | Authorized exact request bytes, source provenance, contract/version, identity, origin correlation and digest |
| Central Control routing | Canonical capability/operation and version mapping, admitted principals, custody, explicit route and message kind, correlation and expiry/replay checks, exact request digest |
| Logic Lab receipt and execution | Verified admitted request, original bytes/digest, authoritative formal result and retained evidence; no factual premise or command authority inferred |
| Central Control return | Exact Logic result bytes/digest unchanged, same governed correlation, authenticated source and recipient |
| Algorithm Lab receipt | Received exact result bytes/digest, status and retention receipt, independently bound to originating request |
| Independent custodian | Verify exact evidence, identity and custody, retention/recovery and negative controls; no reliance on self-declared labels |

No actual four-hop exchange occurred. No institutional receipt was issued. Sender/receiver category strings are not authenticated institutional identity. A local stage result is not a durable receipt, a formal proof, a real case, or independent assurance.

## 4. Carry-forward and stop condition

All seven Node 14 live-binding dependencies remain outstanding. The authentic corpus from Node 13 remains unadmitted. Prior CC and AGCOM information-only transport and historical synthetic tests must not be relabelled as qualified bidirectional reasoning evidence.

The Committee seal requires a separate decision before live binding, independent assurance, final acceptance or agent activation. Node 16 may only prepare a human decision packet under current authority; independent assurance itself is held and cannot begin via Continue. Committee review must explicitly settle the versioned CC contract, actual desktop binding, approved route and identity/custody controls, authentic corpus and required independent assurance scope. Do not merge PR #28 or its parent, alter CC/AGCOM repositories or activate services.

The existing preflight artifact-name inventory is bookkeeping, not verified evidence. Supplying names cannot establish readiness or independently authorize assurance. Maintain the evidence hold until source-linked receipts and authority are verified.
