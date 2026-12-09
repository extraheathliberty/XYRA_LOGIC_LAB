# PM-DEV-001 — Principia Mathematica Volume Development Register

**Record:** PM-DEV-001 / v0.1 DRAFT  
**Date:** 9 December 2026, Toronto  
**Scope:** DEVELOPMENT TRACKING / ARCHITECTURE / RESEARCH, NOT NEW RUNTIME AUTHORIZATION  
**Human Owner decision:** 8 December 2026 approves PM-volume/section measurement approach. No Human Committee implementation mandate inferred from decision alone.  
**Current programme:** XYRA_LOGIC_LAB, governed by LOGIC-FND-001 and PRINCIPIA_DISCIPLINE.md.

## Principle and source method

Map PM Volume I, II, III; Parts I–VI; 27 lettered sections, and their numbered
groups into separate XYRA work packages. Historical PM propositions may later
receive row-level mapping only after primary-source mathematical inspection.
A *range* is a topical locator and **not** a statement that every theorem in
that range has been checked.

References for section organization:
- Stanford Encyclopedia of Philosophy, *Principia Mathematica*, Contents section:
  https://plato.stanford.edu/archives/sum2022/entries/principia-mathematica/
- Primary Volume I table of contents, Gutenberg:
  https://www.gutenberg.org/files/78050/78050-h/78050-h.htm

**Do not infer:** reproducing PM's original notation is the mandatory project
goal. The current governing `LOGIC_FOUNDATIONAL_PROGRAM.md` explicitly calls
for a modern domain-neutral logical backbone, inspired by the *discipline* of
Whitehead and Russell and NOT reproducing the entire book as software.

## Controlled gate definitions

| Gate | Necessary evidence | Can claim |
|---|---|---|
| G0 SOURCE_MAPPED | Original PM section/numbered group and controlling source reference | Traceable scope |
| G1 FORMAL_SPECIFIED | Foundation, syntax, semantics, rule assumptions, dependency map | Reviewable design |
| G2 IMPLEMENTED_CANDIDATE | Bounded executable code, branch and commit, unmodified source coverage map | Development only |
| G3 TESTED | Exact SHA, positive/adversarial regression, explicit limits | Tested implementation fragment |
| G4 INDEPENDENTLY_ASSURED | Independent reviewer, reproduction evidence, findings disposition | Independently checked fragment |
| G5 CERTIFIED | Replayable proofs, PM correspondence validated, accepted authority receipt | Certified *specified* fragment only |

Gates are **per section and ultimately per numbered theorem group**, never
automatically inherited from an adjacent unit or a passing repository-wide CI.

## Current coverage by volume (section counts, not mathematical % complete)

| Volume | Mapped sections | Implemented/experimental fragment identified | Complete PM sections (G5) |
|---|---:|---:|---:|
| P1 | 10 | 3 (IA, IB, ID) | 0 |
| P2 | 10 | 0 | 0 |
| P3 | 7 | 0 | 0 |
| TOTAL | 27 | 3 | 0 |

**Do not label 'G2_CANDIDATE' as a certified PM section.** These are coarse
mapping claims based on code in existing **unmerged** PR #21 and PR #22; exact
theorem-by-theorem correspondence and independent verification do not exist.

## Volume section work packages

| ID | PM section | PM numbered range | Current coverage |
|---|---|---|---|
| P1-IA | The Theory of Deduction | *1–*5 | PARTIAL_IMPLEMENTATION |
| P1-IB | Theory of Apparent Variables | *9–*14 | EXPERIMENTAL |
| P1-IC | Classes and Relations | *20–*25 | DESIGN_GAP |
| P1-ID | Logic of Relations | *30–*38 | EXPERIMENTAL |
| P1-IE | Products and Sums of Classes | *40–*43 | NOT_IMPLEMENTED |
| P1-IIA | Unit Classes and Couples | *50–*56 | NOT_IMPLEMENTED |
| P1-IIB | Sub-Classes, Sub-Relations, and Relative Types | *60–*65 | NOT_IMPLEMENTED |
| P1-IIC | One-Many, Many-One and One-One Relations | *70–*74 | NOT_IMPLEMENTED |
| P1-IID | Selections | *80–*88 | NOT_IMPLEMENTED |
| P1-IIE | Inductive Relations | *90–*97 | NOT_IMPLEMENTED |
| P2-IIIA | Definition and Logical Properties of Cardinal Numbers | *100–*106 | NOT_IMPLEMENTED |
| P2-IIIB | Addition, Multiplication and Exponentiation | *110–*117 | NOT_IMPLEMENTED |
| P2-IIIC | Finite and Infinite | *118–*126 | NOT_IMPLEMENTED |
| P2-IVA | Ordinal Similarity and Relation-Numbers | *150–*155 | NOT_IMPLEMENTED |
| P2-IVB | Addition of Relations, and the Product of Two Relations | *160–*166 | NOT_IMPLEMENTED |
| P2-IVC | Principle of First Differences, Multiplication and Exponentiation of Relations | *170–*177 | NOT_IMPLEMENTED |
| P2-IVD | Arithmetic of Relation-Numbers | *180–*186 | NOT_IMPLEMENTED |
| P2-VA | General Theory of Series | *200–*208 | NOT_IMPLEMENTED |
| P2-VB | On Sections, Segments, Stretches, and Derivatives | *210–*217 | NOT_IMPLEMENTED |
| P2-VC | On Convergence, and the Limits of Functions | *230–*234 | NOT_IMPLEMENTED |
| P3-VD | Well-Ordered Series | *250–*259 | NOT_IMPLEMENTED |
| P3-VE | Finite and Infinite Series and Ordinals | *260–*265 | NOT_IMPLEMENTED |
| P3-VF | Compact Series, Rational Series, and Continuous Series | *270–*276 | NOT_IMPLEMENTED |
| P3-VIA | Generalization of Number | *300–*314 | NOT_IMPLEMENTED |
| P3-VIB | Vector-Families | *330–*337 | NOT_IMPLEMENTED |
| P3-VIC | Measurement | *350–*359 | NOT_IMPLEMENTED |
| P3-VID | Cyclic Families | *370–*375 | NOT_IMPLEMENTED |

## Section prioritization and research gates

1. `P1-IA`: formal proof-system claims, source primitive propositions,
   assumptions, rule soundness and replay specification; review existing
   `formal_core.py` and proof-checking V2 independently.
2. `P1-IB` plus `P1-INTRO-2`: explicit choice between historical
   ramified types and modern typed foundation, identity and bound variables;
   preserve Russell-paradox rejection controls and state axiom tradeoffs.
3. `P1-IC` and `P1-ID`: typed class and relation semantics with
   compositional proof rules, countermodels and separate evidence validity.
4. `P1-IE`, `P1-IIA–IIE`: class arithmetic and cardinal prerequisites.
5. `P2-IIIA–IIIB`: governed foundation for `XYRA-FND-CERT-001`,
   a replayable *derived* theorem `1 + 1 = 2`. Host-language arithmetic
   evaluation is explicitly not sufficient.
6. `P2-IV–V` and `P3-V–VI`: defer implementation until dependencies,
   additional authority and proof/evidence contracts are established.

## Assurance and authority boundaries

- LOGIC-FND-001 source calls implementation beyond existing L0 scope
  **NOT YET AUTHORIZED**. This register is a design instrument, not such authorization.
- PR #21, PR #22, PR #23 are not merged, independently admitted or
  Executive-qualification releases.
- Executive trial hold continues; no AIR model invocation, autonomous
  proof search, agent activation or production admission.
- Logic validates entailment **conditional on** premises; MPal/source
  institutions govern source support; Verification and independent Audit
  govern correspondence/assurance; Human Committee controls admission.
- Any numerical progress score is a **coverage label**, not a mathematical
  percentage of PM's complete content.

## Next milestone for review

Formalize `P1-IA` into numbered-group specification entries with explicit
dependency and test-map fields; then prepare `P1-IB` typed-foundation choice
for Human Committee. No implementation under undecided authority.
