# XYRA_LOGIC_STANDARD-002 — Executive Condition Entailment (PROPOSED)

**Date:** 2 December 2026 Toronto  
**Status:** DRAFT / NOT ADOPTED / NOT AN EXECUTIVE RUNTIME CONTRACT  
**Owner for proposed standard:** XYRA_LOGIC_LAB, subject to Central Control and Human Committee review  
**Predecessor:** `XYRA_LOGIC_STANDARD-001/v1` (unchanged and internally qualified)

## Proposal and rationale

Current `derive_expected_vote` can treat a complete list of necessary
conditions as sufficient for YES, and a satisfied sufficient claim as YES
despite an independently unresolved necessary condition. This is unsound
unless additional domain-specific rules are explicitly established.

Version 002 is proposed as an **opt-in diagnostic contract**, not a
replacement for v1 and not a rule forcing an Executive vote. It resolves
only the declared, structured, current-action condition table.

## Normative draft semantics (subject to ratification)

**Inputs:** versioned `criterion_analysis` with explicit arrays
`necessary_conditions`, `sufficient_conditions`, and
`blocking_conditions`; unique condition identifiers and states
SATISFIED, NOT_SATISFIED or UNKNOWN; provenance per condition in any
future admitted transport contract.

**No closed-world assumptions:** absent conditions do not establish
truth. An unspecified necessary condition is not assumed satisfied.

**Conservative priority:**
- contradictory states for the same condition identifier: INDETERMINATE
  and a review finding, never an Executive decision;
- established current blocker: NO as a diagnostic implication;
- declared necessary condition NOT_SATISFIED: NO as diagnostic implication;
- any unresolved necessary condition or declared blocker: ABSTAIN;
- an explicitly satisfied sufficient condition with all declared
  necessary conditions satisfied and no established or unresolved
  blocker: YES as a **conditional recommendation**;
- in all other cases: ABSTAIN.

**Semantic caveat:** There is no general theorem that an explicit
sufficient condition must be separately enumerated for any valid YES
decision. This stricter policy deliberately withholds YES in the absence
of explicit sufficiency. Whether that policy is appropriate for a given
Executive decision class must be independently judged and authorized.

**Evidence:** Source references and explicit condition assertions must
be preserved; the diagnostic does not authenticate or establish their
factual truth. Inconsistent or unsupported condition assertions must
fail closed in any future admitted adapter.

## Versioning and migration

1. Retain `XYRA_LOGIC_STANDARD-001/v1` and all historical outputs byte
   for byte. Do not silently change `derive_expected_vote`.
2. Introduce `LOGIC-CONDITION-001/diagnostic/v1` separately under PR #23.
3. Prepare a mapping table from v1 `criterion_analysis` to v2 draft,
   including explicit unknown/missing-state outcomes and opt-in labels.
4. Independently assess policy consistency, source evidence,
   adversarial counterexamples, and negative controls.
5. Obtain Central Control review and any required Human Committee
   decision **before** admission or Executive behavior changes.
6. Only after explicit authorization may Runtime Lab plan one
   authenticated, source-preserving, blinded Executive qualification
   that compares v1 and the proposed contract. Report deltas per AIR;
   a validator test alone is not evidence of improved AI cognition.

## Mandatory negative controls

N1: all necessary SATISFIED, no sufficient evidence => no YES.
N2: sufficient SATISFIED, necessary UNKNOWN => no YES.
N3: blocker SATISFIED and sufficient SATISFIED => no YES.
N4: blocker UNKNOWN => no YES.
N5: contradictory states => INDETERMINATE.
N6: absent governed states => no inferred truth.
N7: v1 historical AIR fixtures unchanged.
N8: authority, production and vote-change flags remain false.

**Admission status:** FALSE. **Executive trials:** HOLD.
**Node 3:** HOLD. **Human Committee:** final authority.
