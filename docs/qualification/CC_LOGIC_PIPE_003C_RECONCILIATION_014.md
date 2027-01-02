# CC-LOGIC-PIPE-003C — Node 14: Central Control dependency reconciliation

Date: 2027-01-01 (Toronto)
Disposition: AMEND — reconciliation complete; institutional binding BLOCKED.
Scope: repository observation, isolated decoder-fragment checks and preparation record only. No desktop, live dispatch, new route, credential use, authority change or Central Control/AGCOM repository write.

## 1. Pinned sources and evidence

| Source | Revision / evidence |
|---|---|
| Logic Lab draft PR #28 | d1e3081c569152cc61cd31aa2a1b0df318be8ee9 |
| Logic Lab parent draft PR #22 | 1fe8c9337664ce8d57e7d1f54b9e4d3b9c753ec0 (unmerged) |
| Central Control main | c76ecbf2a976d85efd7750220635ccfd6a01272c |
| Central Control 003C research candidate branch | 2f297d6af534481f51fc8cbe0948f8615510a9c5 |
| Logic dependency used by CC candidate CI | eb4ed660c3bac61f9d894716a3bba9c837e67ecf |
| AGCOM main | 5bdbc1855ae8aff4c3cb84992fbea80dee97ac97 |

Central Control records examined: [#201](https://github.com/extraheathliberty/XYRA_CENTRAL_CONTROL/issues/201), [#202](https://github.com/extraheathliberty/XYRA_CENTRAL_CONTROL/issues/202), [MAL draft PR #204](https://github.com/extraheathliberty/XYRA_CENTRAL_CONTROL/pull/204), main-branch CC-MAL-DOCTRINE-001 and CC_AGCOM_R2_003_REGISTRY_CONTRACT. The 003C candidate manifest, decoder, tests and dedicated workflow exist on the candidate branch, not the inspected main tree. Candidate presence is not canonical routing admission.

The historical [CC isolated run 48954448396](https://github.com/extraheathliberty/XYRA_CENTRAL_CONTROL/actions/runs/48954448396) logs confirm both exact checkouts, 9/9 Logic AIR tests and 8/8 CC tests, including 50 deterministic repeats. This is retained historical synthetic compatibility evidence **only for that source pair**. Node 13 Logic CI passed 521/521 full tests and 28/28 bounded 003C tests, not a current CC/Logic integration run.

## 2. Two distinct contracts — do not alias

| Property | CC 003C candidate (historic AIR step) | Current Logic PR #28 (assurance candidate) |
|---|---|---|
| Payload identifier | XYRA_LOGIC_REASONING_ASSURANCE_REQUEST_V1 | xyra-logic-assurance-v1 |
| Exact top-level fields | schema_id, correlation_id, object_registry, step | schema, consumer, premises, proposition, evidence_ids |
| Consumer label | XYRA_ALGO_LAB (institution) | ALGORITHM_LAB (contract category) |
| Logic entry point | replay_reasoning_assurance_packet | algo_qualification.qualify |
| Output | VALID_STEP / INVALID_STEP | governed ADVISORY_ONLY with formal verdict |
| Correlation | CC envelope and request field | external signed nonce equality; not AGCOM binding |
| Maximum raw request | 16 KiB | 64 KiB |

The current package initializer does not export the historic AIR function exported by the pinned earlier Logic initializer. A workflow ref update alone cannot establish compatibility. Formal single-step replay and full proposition assessment are different semantics. Neither should silently substitute for the other. The institution/category and capability/work-item names require an explicit governed mapping, not string equivalence. The existing Logic engine remains authoritative only for formal results. Evidence ownership remains separate.

## 3. Bounded empirical check

Using the pinned Python sources read from GitHub, the pure decoder definitions were extracted with Python AST into an isolated local process (no service, no keys, no mocks of a successful formal proof). Executed the real early validation paths; the new-shaped probe was deliberately only a top-level shape probe, not a validated V11 request.

| Check | Observed |
|---|---|
| CC decode_packet on current assurance top-level fields | REQUEST_SCHEMA (PASS: rejected) |
| Logic parse_request on exact historic CC test fixture | request_fields (PASS: rejected) |
| CC decode_packet on own historic fixture | PASS: same decoded object |

3/3 decoder-fragment checks. This is a reproducible shape incompatibility check, not a full cross-repository runtime test. No successful cross-version formal result is claimed.

## 4. AGCOM evidence and limits

AGCOM main contains the bounded Logic bridge workflow and AGCOM_R2_003_INBOX_REGISTRY record. Read-only examination of [AGCOM #32](https://github.com/extraheathliberty/XYRA_AGENT_COMMS_CENTRE_LAB/issues/32) and [Logic #1](https://github.com/extraheathliberty/XYRA_LOGIC_LAB/issues/1) found two historical matching PING/PONG/ACK chains (2026-11-03 and 2026-11-10); two additional initial PING IDs lacked a complete chain in the inspected ledgers. These are information-only GitHub App transport records, not Algo-to-Logic reasoning transport, independently authenticated runtime principal or current binding. No new messages sent.

AGCOM-R2-003's documented allowlist only covers PING/PONG and CC issue-status query/result; 4 KiB envelope cap and five-minute life. This does not admit either 003C payload contract; raw payload caps also differ. A governed envelope/size/expiry strategy is required within the existing architecture. Do not extend the allowlist, chunk, transmit corpora or use alternate routes without approval.

## 5. Seven dependency dispositions

| Required dependency | Observed evidence | Disposition / owner |
|---|---|---|
| canonical_routing_record | CC #201 and candidate branch recovered; not admitted | OPEN — CC reconcile canonical route and actual installed binding |
| governed_capability_registration | candidate manifest has null RID/RI/runtime, UNVALIDATED, execution and production false | OPEN — CC + registry owner approve research-only entry |
| admitted_version_binding | historical pinned pair qualified; current contract incompatible | BLOCKED — CC + Logic decide which separately versioned operation is required; pin sources and qualify |
| agcom_correlation_mapping | two historic information-only chains; 003C not on documented allowlist | OPEN — AGCOM + CC verify principals, expiry, correlation, message kind and exact request/result digest binding |
| separate_key_custody | fixture credentials/local token not independent institutional trust | OPEN — security and source custodians verify admitted keys/RID/RI; no secrets handled here |
| durable_independent_retention | local Logic audit, AGCOM SQLite and historical CI/issue receipts, not independent durable retention | OPEN — evidence custodians establish retention, external anchoring, recovery and access |
| two_lab_receipts | historic CC in-process fixture and AGCOM info-only PING; no authentic Algo/Logic reasoning pair | OPEN — both labs + CC obtain authorized exact request/result receipts, including independent source custody |

All seven remain operationally outstanding. No modification to BindingReadiness required; its full outstanding set remains correct. Node 13 authentic corpus verification also remains blocked.

## 6. Authority and next action

CC #202 records an earlier request for G5 assurance under HC-ALGO-LOGIC-001; the later Logic Committee seal dated 2026-12-23 (4–0, DBH) explicitly authorizes continued pre-assurance preparation and requires a separate decision for live binding, assurance or final acceptance. These are different historical instructions; retain the stricter current hold and request confirmation from the Committee if a conflict remains. CC-MAL doctrine likewise preserves G5/G6. No assurance was initiated.

Recommended engineering return to CC: AMEND (candidate found; maintain original receipt; select and approve explicit version binding and identity mapping). Do not edit CC or AGCOM records from this Logic node. This record is a proposed return, not a CC acknowledgement or completed institutional disposition.

Next Node 15 is restricted to offline paired-receipt preparation and negative-control review under the existing seal. The current bidirectional qualifier also trusts caller-provided REAL_LIVE_VERIFIED/live_binding flags; do not use these as qualification evidence. Real transport requires separate authority, verified custody and closure of the seven dependencies. Do not proceed into independent assurance, production or the AI pilot.
