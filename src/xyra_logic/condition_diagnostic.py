"""LOGIC-CONDITION-001: opt-in, non-agent condition entailment diagnostic.

Pure structured reasoning. It neither evaluates factual premises nor changes
LOGIC-EXEC-001's admitted response contract, votes, or Runtime behavior.
"""
from __future__ import annotations

from collections.abc import Mapping
from typing import Any

STATES = frozenset({"SATISFIED", "NOT_SATISFIED", "UNKNOWN"})
CATEGORIES = ("necessary_conditions", "sufficient_conditions", "blocking_conditions")


class ConditionDiagnosticError(ValueError):
    """Malformed diagnostic request; fail closed rather than guessing."""


def _read_conditions(packet: Mapping[str, Any], category: str) -> list[dict[str, str]]:
    values = packet.get(category)
    if not isinstance(values, list):
        raise ConditionDiagnosticError(f"{category} must be an explicit list")
    output = []
    for index, item in enumerate(values):
        if not isinstance(item, Mapping):
            raise ConditionDiagnosticError(f"{category}[{index}] must be a mapping")
        identifier, state = item.get("id"), item.get("state")
        if not isinstance(identifier, str) or not identifier.strip():
            raise ConditionDiagnosticError(f"{category}[{index}].id must be nonempty")
        if state not in STATES:
            raise ConditionDiagnosticError(
                f"{category}[{index}].state must be one of {sorted(STATES)}"
            )
        output.append({"id": identifier, "state": state})
    return output


def diagnose_conditions(packet: Mapping[str, Any]) -> dict[str, Any]:
    """Conservatively check an explicitly supplied current-action condition set.

    An explicitly satisfied current blocker or violated necessary condition
    establishes NO. YES requires both no unresolved blockers/necessary conditions
    and a satisfied declared sufficient condition. Otherwise ABSTAIN.

    There is intentionally no closed-world assumption: absence of a condition
    is not evidence that it is satisfied. This is a diagnostic, not an order.
    """
    if not isinstance(packet, Mapping):
        raise ConditionDiagnosticError("packet must be a mapping")
    conditions = {name: _read_conditions(packet, name) for name in CATEGORIES}

    states_by_id: dict[str, set[str]] = {}
    for group in conditions.values():
        for item in group:
            states_by_id.setdefault(item["id"], set()).add(item["state"])

    conflicting_ids = sorted(
        key for key, states in states_by_id.items()
        if "SATISFIED" in states and "NOT_SATISFIED" in states
    )
    if conflicting_ids:
        outcome, reason = "INDETERMINATE", "CONTRADICTORY_CONDITION_STATES"
    else:
        n = [item["state"] for item in conditions["necessary_conditions"]]
        s = [item["state"] for item in conditions["sufficient_conditions"]]
        blockers = [item["state"] for item in conditions["blocking_conditions"]]
        if "SATISFIED" in blockers:
            outcome, reason = "NO", "CURRENT_BLOCKER_ESTABLISHED"
        elif "NOT_SATISFIED" in n:
            outcome, reason = "NO", "NECESSARY_CONDITION_FAILED"
        elif "UNKNOWN" in blockers or "UNKNOWN" in n:
            outcome, reason = "ABSTAIN", "CURRENT_CONDITION_UNRESOLVED"
        elif "SATISFIED" in s:
            outcome, reason = "YES", "SUFFICIENT_CONDITION_ESTABLISHED"
        else:
            outcome, reason = "ABSTAIN", "SUFFICIENCY_NOT_ESTABLISHED"

    return {
        "schema_version": "LOGIC-CONDITION-001/diagnostic/v1",
        "outcome": outcome,
        "reason": reason,
        "conflicting_condition_ids": conflicting_ids,
        "evidence_truth_verified": False,
        "executive_vote_changed": False,
        "institutional_decision": False,
        "authority_expansion": False,
        "production_admission": False,
    }
