# PM-DEV-001 / P1-IA-02B — Original derivations of ∗2.01 and ∗2.02

**Date:** 9 December 2026 Toronto  
**Status:** HISTORICAL TWO-STEP PROOFS RECONSTRUCTED FROM SOURCE / DESIGN ONLY  
**Authority:** LOGIC-FND-001 design; no broadened implementation or Runtime trial authority.

## Original primary evidence

[Whitehead and Russell, *Principia Mathematica*, Volume I (1910),
printed p.104, Wikisource transcription and page image](https://en.wikisource.org/wiki/Page:Russell,_Whitehead_-_Principia_Mathematica,_vol._I,_1910.djvu/126).
The explanation of bracketed schema instances and parenthesized definitions
appears [on printed p.102](https://en.wikisource.org/wiki/Page:Russell,_Whitehead_-_Principia_Mathematica,_vol._I,_1910.djvu/124).

The scanned page supplies the source formula, two proof lines and exact
references. The modern text below expands each historical definition rewrite,
not merely a truth-table derivation.

## ∗2.01: Abs (reductio)

**Asserted target:** `⊢ (p ⊃ ∼p) ⊃ ∼p`

1. **Primitive-instance step:** take `Taut` (∗1.2),
   `(x ∨ x) ⊃ x`, substitute `x := ∼p`:
   `⊢ (∼p ∨ ∼p) ⊃ ∼p`.
2. **Definition-rewrite step:** use ∗1.01,
   `p ⊃ q := ∼p ∨ q`, to replace the antecedent
   `∼p ∨ ∼p` with `p ⊃ ∼p`:
   `⊢ (p ⊃ ∼p) ⊃ ∼p`.

**Historical references:** `[Taut (∼p/p)]`, then
`[(1).(∗1.01)]`. These are different *kinds* of proof action:
schema instantiation followed by definitional rewriting.

## ∗2.02: Simp (simplification)

**Asserted target:** `⊢ q ⊃ (p ⊃ q)`

1. **Primitive-instance step:** take `Add` (∗1.3),
   `q ⊃ (x ∨ q)`, substitute `x := ∼p`:
   `⊢ q ⊃ (∼p ∨ q)`.
2. **Definition-rewrite step:** apply ∗1.01 to
   `∼p ∨ q`, obtaining `p ⊃ q`:
   `⊢ q ⊃ (p ⊃ q)`.

**Historical references:** `[Add (∼p/p)]`, then
`[(1).(∗1.01)]`.

## Typed proof object requirements for XYRA

Every proof certificate must preserve:
- the historical theorem ID, printed edition/page, and statement;
- the **source principle** being instantiated, including substitution map;
- distinguishable **DEFINITION_REWRITE** and **PRIMITIVE_SCHEMA_INSTANCE**
  event types;
- each step's resulting expression and referenced earlier step ID;
- the selected formal language, formal foundation and version;
- review/scope fields, independent mathematical assessment, and exact
  eventual executable implementation commit.

## What is established and what is not

**Established by reading the primary source:** the two-step deduction
structure of both numbered theorems and the exact referenced primitives
∗1.2, ∗1.3 and definition ∗1.01.

**Not established:** mechanically replaying the historical proof within a
versioned admitted PM-specific inference kernel, security admission,
independent mathematical signoff, type-system completeness or improved
Executive reasoning. Existing PR #21/22 proof checkers use modern,
not historically identical, rule interfaces.

Boolean countermodels remain a **separate semantic negative control**.
In particular, neither theorem licenses inferring negation from missing
factual evidence; evidence unknown and logical false remain distinct.

## Gate disposition

- G0 SOURCE MAPPING: complete for these **two historical derivations**.
- G1 DESIGN: proof-step structure documented and research-reviewed.
- G2 HISTORICAL REPLAY IMPLEMENTATION: NOT AUTHORIZED / NOT PRESENT.
- G3 HISTORICAL PROOF TEST: NOT PERFORMED; register checks are separate.
- G4 INDEPENDENT ASSURANCE: NOT ATTAINED.
- G5 CERTIFICATION: NOT ATTAINED.
- Executive agents: HOLD.

**Next technical design node:** introduce a schema for versioned proof
certificates with explicit source-instance and definition-rewrite
step roles, then seek authorization for a small isolated checker if
the foundational implementation gate is released.
