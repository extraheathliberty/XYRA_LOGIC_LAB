# P1-IA-01 — Historical primitive ideas and proposition register

**Status:** DRAFT / DESIGN ONLY / NO CHANGE TO L0 ADMISSION  
**Date:** 9 December 2026 (Toronto)  
**Parent:** PM-DEV-001, P1-IA ∗1–∗5; this node covers **∗1** only.  
**Source:** Whitehead & Russell, *Principia Mathematica*, Volume I (1910),
pp. 95–102. [Original text at Project Gutenberg](https://www.gutenberg.org/files/78050/78050-h/78050-h.htm).  
**Authority:** LOGIC-FND-001 design; Human Committee authority reserved for new
implementation, foundational axioms, versioned admissions and any Executive release.

## Research result

This group requires **six primitive ideas**, a definition of material
implication (`*1.01`), elementary inference principles (`*1.1`),
function/type-sensitive inference (`*1.11`), five elementary primitive
proposition schemas (`*1.2`–`*1.6`) and three formation/type-identification
principles (`*1.7`–`*1.72`).

Primitive ideas named in the original: elementary propositions, elementary
propositional functions, assertion of a proposition, assertion of a
propositional function, negation, disjunction. PM's `asserted` distinction
is not synonymous with a Boolean truth value in a model.

## Individual numbered-unit map

This is a **modern interpretation inventory**, not a literal copied
transcription, authorized axiom set, or completed historical proof. Read the
original for precision, especially around variable identification and types.

| PM number | Kind | Paraphrased role | Proposed modern formula or contract | Gate |
|---|---|---|---|---|
| *1.01 | DEFINITION | Material implication | `IMP(p,q) := OR(NOT(p),q)` | G1_DESIGN |
| *1.1 | INFERENCE_PRINCIPLE | Elementary inference from asserted antecedent and implication | `ASSERT(p), ASSERT(IMP(p,q)) -> ASSERT(q)` | G1_DESIGN |
| *1.11 | TYPE_SENSITIVE_INFERENCE | Inference between asserted propositional functions | `ASSERT(phi(x)), ASSERT(IMP(phi(x),psi(x))) -> ASSERT(psi(x))` | G0_MAPPED |
| *1.2 | PRIMITIVE_SCHEMA | Tautology | `IMP(OR(p,p),p)` | G1_DESIGN |
| *1.3 | PRIMITIVE_SCHEMA | Addition | `IMP(q,OR(p,q))` | G1_DESIGN |
| *1.4 | PRIMITIVE_SCHEMA | Permutation | `IMP(OR(p,q),OR(q,p))` | G1_DESIGN |
| *1.5 | PRIMITIVE_SCHEMA | Associative permutation | `IMP(OR(p,OR(q,r)),OR(q,OR(p,r)))` | G1_DESIGN |
| *1.6 | PRIMITIVE_SCHEMA | Summation | `IMP(IMP(q,r),IMP(OR(p,q),OR(p,r)))` | G1_DESIGN |
| *1.7 | FORMATION_PRINCIPLE | Negation retains elementary-proposition status | `ELEMENTARY(p) -> ELEMENTARY(NOT(p))` | G0_MAPPED |
| *1.71 | FORMATION_PRINCIPLE | Disjunction retains elementary-proposition status | `ELEMENTARY(p), ELEMENTARY(q) -> ELEMENTARY(OR(p,q))` | G0_MAPPED |
| *1.72 | TYPE_IDENTIFICATION | Identification of real variables in propositional functions | `TYPE_COMPATIBLE(phi,psi) -> ADMISSIBLE_SHARED_VARIABLE(phi,psi)` | G0_MAPPED |

### Mathematical interpretation notes

1. `*1.01` *defines* material implication in terms of negation and
   disjunction. Replacing it with a primitive `Implies` AST is a convenient
   implementation, but its defining equivalence must remain demonstrable.
2. `*1.1` is a rule about what can be **asserted**, not merely a theorem
   schema `(p ∧ (p→q))→q`. The distinction matters for proof checking.
3. `*1.11` extends assertion/inference to **propositional functions** and
   needs typed domain consistency. A propositional modus-ponens test is not
   enough to certify it.
4. `*1.2`–`*1.6` can be checked as Boolean tautologies under a modern
   interpretation, but that does **not** show their PM primitive role has
   been reproduced. `*1.5` is an associative **permutation**, not simply
   `(p ∨ (q ∨ r)) ↔ ((p ∨ q) ∨ r)`.
5. `*1.7`–`*1.72` concern admissible formation and identification of
   variables/functions. They are **not** truth-table axioms. An untyped
   interpreter cannot claim to have verified them.

## Code crosswalk (read-only examination)

- Existing V2 PR #21 `src/xyra_logic/formal.py`: Boolean semantics,
  implication evaluation, atom enumeration and countermodels.
- Existing V2 PR #21 `src/xyra_logic/proof.py`: modus ponens,
  assumption/dependency tracking and selected natural-deduction rules.
- Existing V2 PR #22 `src/xyra_logic/formal_core.py`: finite Boolean
  semantics and a separate restricted proof checker; no complete type
  discipline or assertion-vs-schema contract.
- **No admitted, source-mapped implementation** of all `*1` primitive
  ideas or the historical foundation. Do not equate these V2 packages.

## G0 / G1 / G2 / G3 / G4 / G5

- G0 **COMPLETED FOR THIS INVENTORY**: 11 distinct numbered entries identified,
  page-range and source anchored; primitive ideas separately listed.
- G1 **DRAFT / REVIEW REQUIRED**: modern candidate expressions and semantic
  distinctions recorded, without adoption of a historical axiom basis.
- G2 **NOT ATTAINED FOR HISTORICAL NODE**: existing code provides partial
  mathematical fragments, not a validated `*1` implementation.
- G3 **NOT ATTAINED FOR HISTORICAL NODE**: design-record validation only.
- G4 **NOT ATTAINED**: no independent mathematical assurance.
- G5 **NOT ATTAINED**: no certified reproduction or admitted theorem.

## Next mathematical gate

Define the exact choice of foundation:
(a) PM's original primitive axiom/inference architecture,
(b) a modern classical natural-deduction calculus,
or (c) separately declared dual-translation with theorem-by-theorem
correspondence. The project doctrine favors a modern domain-neutral
foundation but does not yet select a complete formal calculus.

Acceptance requires independently reviewed typing, formation,
axiom/definition distinction, assertion and evidence separation, and
proof-step soundness, before any historical theorem identity is claimed.

**No model run, Runtime vote, merger, agent activation, or new implementation
authority follows from this document.**
