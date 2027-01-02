"""Focused Layer 4 ALGO-HO-001 corpus admission tests."""
import unittest

from xyra_logic.algo_corpus import (
    AlgorithmCorpusCase, CorpusRejected, admit_qualified_corpus,
    validate_case_shape, stage_corpus, StagedCorpus,
)
from xyra_logic.formal_core import Var


class TestAlgoCorpus004(unittest.TestCase):
    def setUp(self):
        self.case = AlgorithmCorpusCase(
            case_id="HO001-001",
            topic="binary_micro_information",
            premises=(Var("P"),),
            proposition=Var("P"),
            evidence_ids=("evidence-001",),
            source_refs=("ALGO-RECORD-001",),
            provenance_class="REAL_VERIFIED",
            expected_disposition="SUPPORTED",
        )

    def test_real_label_stages_but_does_not_admit(self):
        corpus = stage_corpus("ALGO-HO-001-R1", (self.case,))
        self.assertIsInstance(corpus, StagedCorpus)
        with self.assertRaisesRegex(CorpusRejected, "independent_provenance_verification_required"):
            admit_qualified_corpus("ALGO-HO-001-R1", (self.case,))
        self.assertEqual(corpus.corpus_id, "ALGO-HO-001-R1")
        self.assertEqual(corpus.cases[0].case_id, "HO001-001")

    def test_synthetic_fixture_cannot_enter_qualified_corpus(self):
        synthetic = self.case.__class__(**{
            **self.case.__dict__, "provenance_class": "SYNTHETIC_FIXTURE"
        })
        validate_case_shape(synthetic)
        self.assertEqual(stage_corpus("SYNTHETIC", (synthetic,)).cases, (synthetic,))
        with self.assertRaisesRegex(CorpusRejected, "real_verified_provenance_required"):
            admit_qualified_corpus("ALGO-HO-001-R1", (synthetic,))

    def test_unverified_case_cannot_enter_qualified_corpus(self):
        unverified = self.case.__class__(**{
            **self.case.__dict__, "provenance_class": "UNVERIFIED"
        })
        with self.assertRaisesRegex(CorpusRejected, "real_verified_provenance_required"):
            admit_qualified_corpus("ALGO-HO-001-R1", (unverified,))

    def test_empty_corpus_rejected(self):
        with self.assertRaisesRegex(CorpusRejected, "empty_corpus"):
            stage_corpus("ALGO-HO-001-R1", ())

    def test_unknown_topic_rejected(self):
        bad = self.case.__class__(**{**self.case.__dict__, "topic": "free_form_reasoning"})
        with self.assertRaisesRegex(CorpusRejected, "unknown_topic"):
            validate_case_shape(bad)

    def test_duplicate_case_id_rejected(self):
        with self.assertRaisesRegex(CorpusRejected, "duplicate_case_id"):
            admit_qualified_corpus("ALGO-HO-001-R1", (self.case, self.case))

    def test_provenance_and_premise_references_are_required(self):
        bad = self.case.__class__(**{
            **self.case.__dict__, "source_refs": (),
        })
        with self.assertRaisesRegex(CorpusRejected, "source_refs_required"):
            validate_case_shape(bad)


if __name__ == "__main__":
    unittest.main()
