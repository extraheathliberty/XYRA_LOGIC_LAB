# PM-DEV-001 / P1-IA-02 — Immediate Consequences of the Primitive Propositions

**Date:** 9 December 2026 Toronto  
**Primary source:** Whitehead and Russell, *Principia Mathematica* (1910),
Volume I, ∗2, pp. 102–113, [digitized original](https://www.gutenberg.org/files/78050/78050-h/78050-h.htm).  
**Status:** G0 SOURCE-MAPPED; preliminary G1 design analysis, **NOT** theorem-certified.  
**Authority:** Existing LOGIC-FND-001 design research, with Executive and new implementation holds retained.

## Primary-source observations

The authors explain that early ∗2 results follow by instances of the ∗1
primitive principles, and that references to definitions are logically
distinct from references to previous propositions. They emphasize the
distinction between **a rule of deduction** and an ordinary **premise**.
This is directly relevant to machine-readable proof objects.

The source text identifies the following named results:

| PM label | Principle | Prose-grounded modern reading | Exact PM formula status |
|---|---|---|---|
| ∗2.01 | Abs / reductio | `(p→¬p)→¬p` | Source prose supports interpretation; image equation not independently transcribed |
| ∗2.02 | Simp / simplification | `q→(p→q)` | Prose supports interpretation; original image not checked |
| ∗2.03, ∗2.15–∗2.17 | Transp / transposition | Contra-position-family variants | Exact expressions not transcribed |
| ∗2.04 | Comm / commutative | Antecedent ordering change in nested implication | Exact expression not transcribed |
| ∗2.05, ∗2.06 | Syll / syllogism | Implication chaining, two arrangements | Exact images not transcribed |
| ∗2.08 | Id / identity | `p→p`; *not* equality of objects | Prose-grounded reading |
| ∗2.11 | Excluded middle | `p∨¬p` | Prose-grounded reading |
| ∗2.12–∗2.14 | Double negation | Two directions with intervening lemma | Exact images not transcribed |
| ∗2.18 | Complement of reductio | From `¬p→p` infer `p` | Prose-grounded reading |
| ∗2.21 | False premise implication | False proposition implies any proposition | Prose-grounded reading |
| ∗2.31, ∗2.32 | Associative law | Paired association results | Exact formulas not transcribed |
| ∗2.33 | Definition | Bracket-avoidance notation, *not* theorem | Source prose |

The original section enumerates **68 numbered entries**.
All 68 identifiers have been captured in
`p1_ia_02_consequences.json`, including numbers with no machine-readable
expression in the text view. The register deliberately leaves those
formulas **UNTRANSCRIBED**, rather than manufacturing them from known
tautologies.

## Mathematical specification obligations

1. Preserve **axiom schema**, **instance of schema**, **definition rewrite**,
   **deduction rule**, **premise** and **derived proposition** as separate
   proof-step categories.
2. Record substitutions in axiom/schema instantiation and require admissible
   well-formed expressions; later typed requirements must be explicit.
3. Represent every proof step by rule ID, formula, previous step IDs,
   versioned foundation and assumptions in scope.
4. Check proof dependency DAGs for forward references, dangling references,
   inadmissible substitutions, cycles and unauthorized premise introduction.
5. Keep semantic validity (truth table/countermodel) distinct from a proof
   derived from the specific historical primitive set.
6. Record the **original printed proposition image** and page/identifier
   separately before translating an equation into a modern AST. A prose
   summary is insufficient for line-by-line PM proof certification.
7. Preserve failures and incompleteness: rejected proof does not automatically
   mean a false proposition; the proof calculus may be incomplete.

## Existing XYRA implementation mapping

- PR #21 `formal.py` has bounded truth assignments, satisfaction and
  countermodels. `proof.py` has premise, assume, conjunction and modus
  ponens and scoped implication introduction.
- PR #22 `formal_core.py` contains a different small proof checker,
  canonical certificate mechanisms, and conditional Boolean semantics.
- Neither draft implementation demonstrates reproduction of ∗2 proofs
  line by line from ∗1 primitive axioms. This register does **not** authorize
  any new proof checker, merge, production change or AIR execution.

## Adversarial acceptance plan (not a claim of execution)

| Case | Required future result |
|---|---|
| Claimed `q` from `p`, `p→q` | Permitted inference under declared modus-ponens rule |
| Claimed `p` from `p→q`, `q` | Rejected; countermodel `p=false, q=true` |
| Claim obtained by rewriting definition | Carry the definition ID and substitution trace |
| Rule cited as if it were an empirical premise | Flag rule/premise role substitution |
| Proof step cites future or nonexistent result | Reject malformed certificate |
| `p→p` interpreted as equality of individuals | Reject type/subject confusion |
| Classical excluded middle applied to an undeclared logic | Require formal-system identity |
| Claimed original ∗2 formula based only on the prose summary | Require image-level transcription and mathematical review |

## Current gate disposition

- **G0:** Source enumeration of 68 numbered entries COMPLETED;
  name/description corroborated for the selected important propositions.
- **G1:** Preliminary requirements drafted; formal rule calculus and exact
  proposition-level correspondences still **OPEN**.
- **G2–G5:** NOT ATTAINED for this PM historical unit.
- **Executive Runtime:** HOLD, no live qualification.
- **Independent mathematical assurance:** NOT PERFORMED.

**Next sub-node:** inspect original equation images and hand-record exact
formula/derivation of ∗2.01 and ∗2.02, then establish the dependency chain
back to the ∗1 primitive principles. Only then attempt a separate bounded
certificate under a **specifically authorized** implementation gate.
