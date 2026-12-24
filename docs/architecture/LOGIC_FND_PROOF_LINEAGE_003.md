# LOGIC-FND-PROOF-LINEAGE-003

Status: BOUNDED DESIGN NODE
Date: 2026-12-23
Repository: XYRA_LOGIC_LAB
Parent: CC-LOGIC-PIPE-003C Gate 09 closeout

## Purpose

Define the next internal Logic Lab layer: a replayable proof object whose conclusion is accepted only when every derivation step is connected to declared premises or a previously validated step.

This is a Logic Lab design and validation boundary. It does not authenticate evidence, establish premise truth, create Central Control authority, or qualify a live consumer.

## Current foundation reused

- Formula objects: Var, Not, And, Or, Imp, and Iff.
- Existing bounded natural-deduction checker and proof-step rules.
- Canonical proof certificate encoding and digest replay.
- Existing fail-closed structural audit and deterministic test model.

## Lineage contract

1. The premise registry is created only from the request's declared premises.
2. A premise receives a stable identifier before derivation begins.
3. A derived step must identify its rule and all predecessor identifiers.
4. Every predecessor must already exist and must have passed validation.
5. A failed, duplicate, forward, or colliding identifier never enters the registry.
6. The final conclusion must equal the last validated proof step.
7. No ambient facts, evidence claims, or unlisted premises may be recruited.
8. The complete object must be canonical and replayable.

## Small controlled example

Declared premises:

- p1: P → Q
- p2: P

Validated derivation:

- d1: p1, premise
- d2: p2, premise
- d3: Q, imp_elim(d1, d2)

Accepted conclusion: Q.

Rejected variants:

- d3 references p3, which was never declared.
- d3 references d4, a later step.
- d3 uses an unsupported rule.
- the claimed conclusion differs from d3.
- a failed step is later reused as if valid.

## Layer 2 disposition

The design boundary is now recorded. Implementation should proceed as a separate, focused proof-lineage node with deterministic positive and negative tests. It must not modify the 003C closeout, live routing, evidence authority, production status, or assurance boundary.

## Committee evidence

- Parent 003C closeout preserved.
- Current formal core inspected and reused rather than replaced.
- Existing proof certificate path identified as the serialization/replay base.
- No new authority or live integration claimed.
