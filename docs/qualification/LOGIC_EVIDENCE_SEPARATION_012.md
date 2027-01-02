# LOGIC-EVIDENCE-SEPARATION-012

Status: EVIDENCE-SEPARATION QUALIFICATION
Date: 2027-01-01
Parent: LOGIC-TEACHER-STUDENT-011

## Boundary under test

Formal validity and premise support are separate outputs.

## Cases

- valid proof with no evidence → REQUEST_EVIDENCE;
- valid proof with identified but unverified evidence → FORMAL_VALID_EVIDENCE_UNVERIFIED;
- valid proof with external support reported → FORMAL_VALID_EXTERNAL_SUPPORT_REPORTED;
- invalid proof with evidence references → FORMAL_REJECTED;
- duplicate or unknown evidence identifiers → rejected.

## Required interpretation

Even when external support is reported, the Logic Lab does not convert that report into a fact claim. The Evidence System owns premise support; the Logic Lab owns formal structure.

## Committee evidence

- fact_claim remains false in every result;
- formal validity does not establish premise truth;
- evidence status is preserved and attributed;
- fail-closed identifier and state validation is applied.
