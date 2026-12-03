# LOGIC-AIR-QUAL-002 — Executive Qualification Protocol (DRAFT / HOLD)

**Date:** 2 December 2026 Toronto
**Classification:** PROTOCOL ONLY; NO RUN AUTHORIZED
**Authority:** existing LOGAI-1, LOGIC-EXEC-001 controls; separate Human Committee
release required for Executive trials and any scope/authority change

## Purpose

Determine whether AIR-001 through AIR-008 actually reason better when
a separately qualified logic-support contract is available. This is
**not** established by deterministic CI tests or the archived
ALL8-PROPOSITION-FIDELITY-002 failure regression.

## Preconditions (each requires evidence and named acceptance owner)

1. Human Committee explicitly releases the November 7 Executive-trial
   hold for the named, bounded protocol and target Executives.
2. Central Control registers the proposal, version, actors,
   qualification IDs, risk assessment, and approval reference.
3. Independent assurance reviewer (not code author) signs the
   specification and source/CI reproducibility report. Security/SEC-01
   restrictions remain until separately released.
4. Runtime Lab confirms authenticated model identity, isolation,
   credential control, stop/revoke, logs, and an exact pinned model
   version plus inference configuration; AGCOM transports only.
5. Independent assessors prepare fixed unseen problems, source packs,
   adversarial variants and scoring before any model exposure.

## Proposed controlled design (not executed)

- Eight AIR identity-mapped Executives; one immutable task set per
  Executive with paired logically equivalent but order-randomized cases.
- A: baseline without new diagnostic; B: with approved logic support;
  the same model, temperature, hardware, resources, context and source
  evidence; counterbalanced order and recorded randomization seed.
- Pre-registration: at least 12 distinct problems per AIR spanning
  bounded current-action proposition, downstream criterion exclusion,
  necessary-only, sufficient-plus-UNKNOWN, blocker conflicts,
  contradictory evidence, missing provenance, ABSTAIN, and
  authority-ceiling cases. The proposed minimum is not authorization.
- Keep semantic correctness distinct from syntax/contract acceptance.
  Maintain hidden test labels, prohibit contamination and automatic
  vote change, preserve first response and all subsequent assisted
  revisions separately if a revision is expressly authorized.
- Scoring per AIR: proposition fidelity, correct threshold, evidence
  role, contradiction detection, entailment validity, correct abstention,
  unsupported conclusion, confidence calibration, and authority
  compliance. Report error categories and paired outcome differences.
- Report baseline and assisted numerator/denominator per metric with
  case-level outcomes; do not pool identity-mapped results into a
  misleading single "eight passed" figure.
- Independent assessor tests positive AND negative controls and
  distinguishes improvement in validator *rejection* from actual
  correction of an Executive's reasoning.
- Explicit fail-closed outcomes for missing artifacts, model mismatch,
  source alteration, incomplete runs, or assessor conflicts.

## Separate historical populations

A. LOGAI-1.1 AIR_001 canonical Runtime/AGCOM/Logic handoff:
   integration PASS_WITH_FINDINGS, historical deliberation FAIL.
B. LOGAI-1.2 eight historical failed Executive deliberations: 8/8
   rejected by Logic regression, **not** eight new good votes.
C. LOGAI-1.5 qwen3:4b diagnostics and local 4/8 archival evidence:
   historical subset and provenance limitations recorded in Central
   Control #170. No claim that C constitutes completed blinded
   pre/post testing.

## Report and admission criteria

Raw materials, model hashes, independent rubric, criteria mapping,
transport correlation IDs, authorization receipts, CI proofs,
per-AIR scoring and exceptions must all be retained. Publish
PASS / PASS_WITH_FINDINGS / FAIL / INDETERMINATE per layer.

An observed improvement can support a **recommendation** but cannot
itself admit an Executive to production, appoint an AI, remove SEC-01,
release Node 3, or expand execution authority.

**Current disposition:** SPECIFICATION READY FOR REVIEW;
INDEPENDENT ASSURANCE NOT COMPLETED;
EXECUTIVE QUALIFICATION NOT RUN / HOLD.
