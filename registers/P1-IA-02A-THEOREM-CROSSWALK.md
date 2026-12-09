# PM-DEV-001 / P1-IA-02A — ∗2.01 and ∗2.02 theorem correspondence

**Date:** 9 December 2026 Toronto  
**Status:** G1 DESIGN CANDIDATE; semantic demonstration is NOT original-PM proof certification.  
**Authority:** Existing LOGIC-FND-001 design only. Executive qualification remains on hold.

## Primary and corroborating sources

- Whitehead and Russell, *Principia Mathematica* (1910), Volume I,
  ∗2, pp. 104–105. Source prose and separate displayed equations:
  https://www.gutenberg.org/files/78050/78050-h/78050-h.htm
- Stanford Encyclopedia of Philosophy, *The Notation in Principia
  Mathematica*, identifying the five basic axiom schemas and the
  distinction between formal definitions and inference:
  https://plato.stanford.edu/entries/pm-notation/
- Independent scholarly transcription of modern symbolic forms:
  https://link.springer.com/content/pdf/10.1023/A%3A1022647915955.pdf
  (∗2.01, ∗2.02 in its PM-problem inventory).

Historical source prose identifies ∗2.01 as **Abs** and ∗2.02 as **Simp**.
The candidate formulas below are independently corroborated in modern
notation, but **the original 1910 equation and each historical proof step
have not yet been image-transcribed, reconciled or independently signed off**.
No original-PM derivation is claimed.

## Two exact modern theorem *candidates*

- ∗2.01 / Abs: `(p → ¬p) → ¬p`.
- ∗2.02 / Simp: `q → (p → q)`.

These formulas are valid for every classical Boolean valuation, but
validity under Boolean semantics is different from deriving them
*from Whitehead and Russell's specified ∗1 primitives*.

## Explicit check obligations

1. Reconstruct the *original* PM expression and the displayed original
   demonstration (Dem.) for each number from primary-source image.
2. Record, in order, each cited prior result, instantiation, substitution
   environment, and final inference, preserving proof and meta-rule
   distinctions. The 1910 text explicitly uses ∗1.11 inference in the
   explanation of ∗2.06. No assertion that this is also the precise
   dependency chain of ∗2.01 or ∗2.02 is permitted before inspection.
3. Check each candidate Boolean formula over all valuations of
   its declared atoms using **a test-only oracle**, without changing
   the formal kernel or adopted standard.
4. Reject invalid lookalikes, notably `(p → ¬p) → p` and
   `q → (q → p)`; record counterexamples.
5. Compare with the exact pinned V2 proof-checker APIs only after a
   governed choice of historical axiom system vs modern natural
   deduction has been made. A proof in a different calculus is
   a *modern counterpart*, not PM-original proof replay.
6. Independent mathematics reviewer must sign off on historical image
   transcription, formula equivalence and each proof dependency
   before G4/G5 can be recorded.

## Effect on institutional decisions

- A valid derivation is **conditional on its stated premises**.
- Neither Abs nor Simp determines source truth, threshold applicability,
  institutional policy, Runtime permission or the correct Executive vote.
- For an Executive inference `P→Q, Q, therefore P`, a countermodel
  `P=false, Q=true` invalidates the inference without authorizing the
  Logic Lab to change the vote.
- The opposite mistake, interpreting mere **absence of evidence for P**
  as established `¬P`, is not a permissible use of ∗2.01.
- No changes to AIR ballots, Executive behavior, production authority,
  CI conformance semantics or Human Committee voting are authorized.

## Gate result

G0: theorem numbers and source commentary mapped.  
G1: modern candidates and acceptance tests specified.  
G2: no new historical proof implementation.  
G3: bounded modern Boolean test evidence only, not original-PM proof replay.  
G4–G5: not attained.  
**Next node:** original-image transcription and exact proof-step dependencies
of ∗2.01, starting from ∗1; then ∗2.02.
