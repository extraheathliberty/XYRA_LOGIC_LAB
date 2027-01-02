"""Bounded premise/proof lineage validation.

Every declared premise and derived output has a stable identifier. References
must point only to declared premises or previously validated derivations.
This module validates formal lineage only; it does not validate premise truth,
evidence support, identity, authentication, or institutional authority.
"""
from dataclasses import dataclass
from typing import Iterable

from xyra_logic.formal_core import ProofStep, check_proof


class LineageRejected(ValueError):
    """The proof object cannot be admitted to the lineage registry."""


@dataclass(frozen=True)
class LineagePremise:
    identifier: str
    formula: object


@dataclass(frozen=True)
class LineageStep:
    identifier: str
    formula: object
    rule: str
    refs: tuple[str, ...] = ()


@dataclass(frozen=True)
class LineageResult:
    conclusion_id: str
    validated_ids: tuple[str, ...]


def _identifier(value):
    return isinstance(value, str) and bool(value)


def validate_lineage(
    premises: Iterable[LineagePremise],
    steps: Iterable[LineageStep],
    conclusion_id: str,
) -> LineageResult:
    """Validate a complete, ordered proof lineage.

    Premises are admitted first. Each derivation must reference only a
    declared premise or an earlier validated derivation. Invalid outputs are
    never added to the registry. The final validated step must be the claim.
    """
    if not _identifier(conclusion_id):
        raise LineageRejected("invalid_conclusion_identifier")

    premise_list = tuple(premises)
    step_list = tuple(steps)
    if not step_list:
        raise LineageRejected("empty_derivation")

    registry = {}
    formal_premises = []
    proof_steps = []
    proof_index = {}
    for premise in premise_list:
        if not isinstance(premise, LineagePremise) or not _identifier(premise.identifier):
            raise LineageRejected("invalid_premise")
        if premise.identifier in registry:
            raise LineageRejected("duplicate_identifier")
        registry[premise.identifier] = (premise.formula, "premise")
        formal_premises.append(premise.formula)
        proof_index[premise.identifier] = len(proof_steps)
        proof_steps.append(ProofStep(premise.formula, "premise", ()))

    for step in step_list:
        if not isinstance(step, LineageStep) or not _identifier(step.identifier):
            raise LineageRejected("invalid_step")
        if step.identifier in registry:
            raise LineageRejected("duplicate_identifier")
        if not isinstance(step.refs, tuple) or any(not _identifier(ref) for ref in step.refs):
            raise LineageRejected("invalid_references")
        if len(set(step.refs)) != len(step.refs):
            raise LineageRejected("duplicate_references")
        if any(ref not in registry for ref in step.refs):
            raise LineageRejected("unknown_or_forward_reference")

        if step.rule == "premise":
            if len(step.refs) != 1 or registry[step.refs[0]][0] != step.formula:
                raise LineageRejected("premise_binding_failed")
            refs = ()
        else:
            refs = tuple(proof_index[ref] for ref in step.refs)

        candidate = ProofStep(step.formula, step.rule, refs)
        if not check_proof(formal_premises, tuple(proof_steps) + (candidate,), step.formula):
            raise LineageRejected("invalid_derivation")
        proof_index[step.identifier] = len(proof_steps)
        proof_steps.append(candidate)
        registry[step.identifier] = (step.formula, "derived")

    if step_list[-1].identifier != conclusion_id:
        raise LineageRejected("conclusion_not_last_step")
    return LineageResult(conclusion_id, tuple(registry))
