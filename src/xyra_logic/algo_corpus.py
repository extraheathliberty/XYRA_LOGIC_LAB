"""Governed ALGO-HO-001 corpus intake and admission checks.

Shape validation is separate from corpus qualification. All records remain
staged until an independently authorized provenance-verification path exists.
A caller-provided provenance label is not evidence of verification.
"""
from dataclasses import dataclass
from typing import Iterable


ALGO_HO_001_TOPICS = frozenset({
    "binary_micro_information",
    "atomic_decomposition",
    "unsupported_inference",
    "object_identity",
    "evidence_classification",
    "premature_termination",
    "contradictory_premises",
})
PROVENANCE_CLASSES = frozenset({"REAL_VERIFIED", "SYNTHETIC_FIXTURE", "UNVERIFIED"})
EXPECTED_DISPOSITIONS = frozenset({
    "SUPPORTED", "REFUTED", "UNDETERMINED", "BLOCKED_CONTRADICTION",
    "REQUEST_EVIDENCE",
})


class CorpusRejected(ValueError):
    """A corpus record cannot be admitted at the requested boundary."""


@dataclass(frozen=True)
class AlgorithmCorpusCase:
    case_id: str
    topic: str
    premises: tuple[object, ...]
    proposition: object
    evidence_ids: tuple[str, ...]
    source_refs: tuple[str, ...]
    provenance_class: str
    expected_disposition: str
    object_ids: tuple[str, ...] = ()


@dataclass(frozen=True)
class StagedCorpus:
    corpus_id: str
    cases: tuple[AlgorithmCorpusCase, ...]


@dataclass(frozen=True)
class QualifiedCorpus:
    corpus_id: str
    cases: tuple[AlgorithmCorpusCase, ...]


def _nonempty_strings(values):
    return (isinstance(values, tuple) and bool(values) and
            all(isinstance(value, str) and bool(value) for value in values))


def validate_case_shape(case: AlgorithmCorpusCase):
    if not isinstance(case, AlgorithmCorpusCase) or not case.case_id:
        raise CorpusRejected("invalid_case")
    if case.topic not in ALGO_HO_001_TOPICS:
        raise CorpusRejected("unknown_topic")
    if not isinstance(case.premises, tuple):
        raise CorpusRejected("premises_not_tuple")
    if case.provenance_class not in PROVENANCE_CLASSES:
        raise CorpusRejected("unknown_provenance_class")
    if case.expected_disposition not in EXPECTED_DISPOSITIONS:
        raise CorpusRejected("unknown_expected_disposition")
    if not _nonempty_strings(case.evidence_ids):
        raise CorpusRejected("evidence_ids_required")
    if len(set(case.evidence_ids)) != len(case.evidence_ids):
        raise CorpusRejected("duplicate_evidence_ids")
    if not _nonempty_strings(case.source_refs):
        raise CorpusRejected("source_refs_required")
    if case.object_ids and not _nonempty_strings(case.object_ids):
        raise CorpusRejected("invalid_object_ids")
    return case


def stage_corpus(corpus_id: str, cases: Iterable[AlgorithmCorpusCase]) -> StagedCorpus:
    if not isinstance(corpus_id, str) or not corpus_id:
        raise CorpusRejected("invalid_corpus_id")
    case_list = tuple(cases)
    if not case_list:
        raise CorpusRejected("empty_corpus")
    seen = set()
    for case in case_list:
        validate_case_shape(case)
        if case.case_id in seen:
            raise CorpusRejected("duplicate_case_id")
        seen.add(case.case_id)
    return StagedCorpus(corpus_id, case_list)


def admit_qualified_corpus(corpus_id: str, cases: Iterable[AlgorithmCorpusCase]):
    """Admission remains on hold; a provenance label is not verification."""
    staged = stage_corpus(corpus_id, cases)
    if any(case.provenance_class != "REAL_VERIFIED" for case in staged.cases):
        raise CorpusRejected("real_verified_provenance_required")
    raise CorpusRejected("independent_provenance_verification_required")
