# P1-IA — Theory of Deduction: numbered-group specification

**PM-DEV-001 node:** P1-IA / v0.1, 9 December 2026 Toronto  
**Status:** RESEARCH AND DESIGN, not a certified historical proof reproduction.  
**Mandate:** Existing LOGIC-FND-001 design scope only; Human Committee decides any new implementation or Executive release.

## Source and fidelity

The *1910 original Volume I* lists Section A at p. 94, and the five groups as
follows: [Project Gutenberg, original edition](https://www.gutenberg.org/files/78050/78050-h/78050-h.htm).

| Unit | PM group | Historical heading | First page | Proposed gate |
|---|---|---|---:|---|
| P1-IA-01 | *1 | Primitive Ideas and Propositions | 95 | G1_DESIGN_CANDIDATE |
| P1-IA-02 | *2 | Immediate Consequences of the Primitive Propositions | 102 | G1_DESIGN_CANDIDATE |
| P1-IA-03 | *3 | The Logical Product of two Propositions | 114 | G1_DESIGN_CANDIDATE |
| P1-IA-04 | *4 | Equivalence and Formal Rules | 120 | G1_DESIGN_CANDIDATE |
| P1-IA-05 | *5 | Miscellaneous Propositions | 128 | G0_SOURCE_MAPPED |

The headings and initial page references are transcribed from the source
table of contents. **This is not yet an inventory of individual PM statements
or theorems** (such as *1.2, *2.01, *3.35). Thus no proposition-level
equivalence or PM derivation is claimed. The next micro-node can inventory
these directly, one at a time, with explicit source location.

## Selected modern system design (provisional)

- Language: classical two-valued propositional expressions (atomic variables,
  negation, conjunction, disjunction, material conditional, biconditional).
- Semantics: total Boolean valuations of a declared finite set of atoms.
- Consequence: \(\Gamma \models \varphi\) iff no valuation makes
  every premise in \(\Gamma\) true and \(\varphi\) false.
- Derivation: \(\Gamma \vdash_S \varphi\) only when a proof
  certificate passes *the rules of a named calculus S*.
- **Soundness obligation** for each admitted rule: accepted proofs must
  preserve semantic consequence. Passing known examples is not a proof of
  unrestricted soundness.
- **Completeness obligation**: separate from soundness, and not claimed for
  the existing bounded rule sets.
- Vacuity: inconsistency of premises can yield classical entailment but
  must remain visible to decision-support consumers.
- PM historical primitive propositions and modern proof rules must **not**
  be called equivalent unless their actual correspondence has been reviewed.

## Existing code: exact boundaries

- PR #21 (draft, unmerged), `formal.py`: finite valuations, Boolean syntax,
  satisfiability, countermodels, and a bound of 16 atoms; `proof.py`:
  limited natural deduction including premise, conjunction, modus ponens,
  double negation and implication introduction with assumption discharge.
- PR #22 (draft, stacked on #21), `formal_core.py`: similar classical
  propositional semantics and a *different* restricted rule interface
  including no general implication-introduction/discharge. The PR has
  proof certificates and audit utilities, not independently admitted.
- Interfaces differ (e.g. `Atom` vs `Var`; `Implies` vs `Imp`;
  differing rule names and discharge support). The next integration gate
  requires a normalized mathematical specification and deliberate API
  reconciliation, **not** blind interchangeability.
- No claims regarding PM's original higher-type extensions, arithmetic,
  autonomous reasoning or factual truth.

## Detailed requirements and negative tests

### P1-IA-01 — Primitive Ideas and Propositions

**Current mapping:** PARTIAL_CONCEPTUAL_AND_CODE. **Gate:** G1_DESIGN_CANDIDATE.

**Proposed specification**
- Declare propositional grammar and formation rules
- Declare axiom or natural-deduction system and differences from historical PM
- Distinguish axiom, definition, premise, hypothesis and theorem in result metadata

**Acceptance and adversarial checks**
- All accepted expressions well formed
- All admitted primitive assertions traceable to a versioned foundation
- Invalid symbols and malformed trees rejected
- Explicit record of PM axioms adopted, translated or not adopted

**Open gaps**
- No approved exact mapping from PM primitive propositions to the chosen modern axiom system
- Primitive propositions, definition and inference rules are not yet represented as fully distinct versioned objects
- Type and substitution admissibility are not certified

### P1-IA-02 — Immediate Consequences of the Primitive Propositions

**Current mapping:** PROOF_RULE_CANDIDATE. **Gate:** G1_DESIGN_CANDIDATE.

**Proposed specification**
- Formally state each inference rule with premises and side conditions
- Track derivation dependencies and scope
- Associate every derived result with an applicable system and rule version

**Acceptance and adversarial checks**
- Positive modus ponens, valid conjunction inferences
- Reject dangling/forward references and arbitrary theorem assertion
- Independently compare accepted proof steps against Boolean semantics
- Provide countermodel for selected invalid proposed conclusions

**Open gaps**
- Proof-rule fragment incomplete relative to PM
- Rule soundness not independently established for each mapped theorem
- No canonical numbered PM theorem/result equivalence map

### P1-IA-03 — The Logical Product of two Propositions

**Current mapping:** CONJUNCTION_FRAGMENT. **Gate:** G1_DESIGN_CANDIDATE.

**Proposed specification**
- Declare semantics of conjunction in modern calculus
- Specify introduction, left/right elimination and soundness obligations
- Identify historical notation and translation assumptions

**Acceptance and adversarial checks**
- Truth table of conjunction exhaustive for 2 atoms
- Derive each conjunct from conjunction with valid references
- Do not derive unrelated atom from a conjunct
- Independent semantic oracle and certificate replay where supported

**Open gaps**
- Conjunction operations exist but equivalence to PM definitions/theorems not established
- No signed, independently reproduced PM-specific proof mapping

### P1-IA-04 — Equivalence and Formal Rules

**Current mapping:** BICONDITIONAL_AND_RULE_FRAGMENT. **Gate:** G1_DESIGN_CANDIDATE.

**Proposed specification**
- Specify material biconditional separately from proof equivalence
- Specify substitution, theorem application and assumption discharge rules
- Define normal form for replayable equivalence proofs

**Acceptance and adversarial checks**
- Biconditional true precisely when truth values agree
- Reject invalid equivalence introduction without both directions
- Reject undischarged assumptions as unconditional theorem
- Trace each formal rule to approved calculus and explicit caveats

**Open gaps**
- Biconditional truth evaluation exists but full equivalence proof-calculus and all formal side conditions not established
- Proof implication-introduction handling varies by implementation; governance choice pending

### P1-IA-05 — Miscellaneous Propositions

**Current mapping:** UNMAPPED_PM_THEOREMS. **Gate:** G0_SOURCE_MAPPED.

**Proposed specification**
- Inventory each numbered proposition after direct primary-source review
- Record transformations and any assumptions from previous groups
- Mark unsupported historical constructs as non-translated

**Acceptance and adversarial checks**
- Complete proposition inventory with primary source anchors
- Per-theorem formalization trace and dependency list
- Distinguish sound proof from countermodel and resource-limited unknown
- Independent reviewer approves exact theorem correspondence

**Open gaps**
- The actual individual PM propositions in *5 have not been transcribed/mapped one by one
- No evidentiary basis for asserting section-level implementation


## Foundational distinctions and prerequisites

1. Mathematical objects: axiom ≠ definition ≠ empirical premise ≠ scoped
   assumption ≠ proven theorem.
2. The formal system must be identified on every proof and countermodel.
3. A proof checker alone does not judge the factual truth of a premise.
4. The **P1-INTRO-2** type-system choice remains an upstream issue for
   claiming PM-level historical fidelity; ordinary propositional
   semantics can be designed and tested without that expansion.
5. Historical proof mapping must be versioned and assessed independently.
6. No G4 independent assurance or G5 certification can follow from author
   review or green CI alone.
7. Separate authorised implementation gates remain required by
   `LOGIC_FOUNDATIONAL_PROGRAM.md`.

## Next decision point

Request independent mathematical design review of this spec and select
the target formal calculus for P1-IA (historical reconstruction, modern
natural deduction, or explicit dual mapping). Until the choice is governed,
record all correspondence as **CANDIDATE**, not formally established.
