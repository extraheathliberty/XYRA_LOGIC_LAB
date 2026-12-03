# LOGIC-CONDITION-001 — Necessary/Sufficient Condition Diagnostic

**Date:** 2 December 2026 (Toronto)
**Classification:** NON-AGENT / ISOLATED REASONING DIAGNOSTIC
**Status:** DEVELOPMENT PR; no runtime or production admission

## Observation

The existing `LOGIC-EXEC-001` `derive_expected_vote` routine returns YES
when all necessary conditions are satisfied even if no sufficient condition
is established. It can also return YES when a sufficient condition is marked
satisfied but a separately declared necessary condition is UNKNOWN.

These are potential unsound entailment patterns. They require independent
assessment before any amendment to the Executive validator, schema or standard.

## Bounded diagnostic

`src/xyra_logic/condition_diagnostic.py` provides a pure, deterministic
`diagnose_conditions` function. It accepts only explicit structured
SATISFIED / NOT_SATISFIED / UNKNOWN condition states. It does not invent
evidence states or authorize an Executive outcome.

Conservative tri-state rules:

- established current-action blocker -> NO
- failed necessary condition -> NO
- unresolved blocker or necessary condition -> ABSTAIN
- all declared necessary conditions resolved, no blocker, an explicit
  sufficient condition established -> YES
- otherwise -> ABSTAIN
- contradictory condition states -> INDETERMINATE

**Formal caveat:** A sufficient condition in this diagnostic is a declared
sufficiency assertion, not a mechanically proven theorem. No factual truth or
policy sufficiency is established by the diagnostic itself.

## Governance and integration gate

The existing `exec_validation.py`, `standard.py`, request/response
schemas, and historical fixtures are **unchanged**. No AIR agent was invoked,
no vote was modified, and no AGCOM messages were sent. This diagnostic
cannot be silently substituted into admitted Runtime behavior.

Adoption into the Executive validator would change conformance semantics
under `XYRA_LOGIC_STANDARD-001` and requires separate governed versioning,
compatibility evaluation, regression qualification, Central Control review,
and Human Committee authority where applicable. Open PR #21 and #22 remain
under their existing review and Executive-trial holds.

## Acceptance criteria

Ten independent unittest cases:
- necessary-is-not-sufficient;
- unknown necessary despite satisfied sufficiency;
- blocker priority;
- failed necessary condition;
- valid jointly established sufficiency;
- unknown blocker;
- failed sufficient does not entail NO;
- empty conditions;
- conflicting states;
- malformed packet fail-closed.

Success in these tests qualifies only this diagnostic, not Executive thinking.
