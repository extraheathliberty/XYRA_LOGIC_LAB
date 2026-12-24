# LOGIC-TEACHER-STUDENT-009

Status: BOUNDED EDUCATIONAL TEST HARNESS
Date: 2026-12-23
Parent: ALGO-CC-HANDOFF-001 Committee Decision Seal

## Purpose

Provide a controlled Teacher/Student test format for the Logic Lab. The Teacher defines a formal task; the Student submits premises, derivation steps, a conclusion, and optional evidence references.

## Logic Lab responsibilities

- validate formal proof structure;
- reject unsupported inference;
- detect unknown, duplicate, forward, or invalid dependencies;
- request evidence when required evidence is absent;
- preserve the distinction between formal validity and premise truth.

## Teacher responsibilities

- define the assignment and learning objective;
- identify the requested evidence requirements;
- interpret the educational result;
- retain responsibility for instruction and grading.

## Student responsibilities

- submit a complete reasoning object;
- identify premises and derivation dependencies;
- avoid unsupported converse or object-identity claims;
- provide evidence references when required.

## Test cases

- valid modus ponens with evidence → PASS_WITH_FINDINGS;
- valid formal reasoning without evidence → REQUEST_EVIDENCE;
- unsupported converse → FAIL_FORMAL;
- contradictory premises without a valid derivation → FAIL_FORMAL;
- assignment mismatch → rejected packet.

## Boundary

These are laboratory educational tests. They do not establish learning causation, premise truth, teacher authority, student qualification, production capability, or independent assurance.

## Committee evidence

Teacher/Student harness added and tested against the existing proof-lineage validator. No agent was activated and no live consumer was admitted.
