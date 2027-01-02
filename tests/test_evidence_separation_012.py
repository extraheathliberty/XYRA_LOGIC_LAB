"""Focused Node 12 evidence-separation tests."""
import unittest

from xyra_logic.evidence_separation import (
    EvidenceSeparationRejected, separate_formal_and_evidence,
)


class TestEvidenceSeparation012(unittest.TestCase):
    def test_valid_formal_result_without_evidence_requests_evidence(self):
        result = separate_formal_and_evidence(True, ())
        self.assertEqual(result.status, "REQUEST_EVIDENCE")
        self.assertFalse(result.fact_claim)

    def test_valid_formal_result_with_identified_evidence_remains_unverified(self):
        result = separate_formal_and_evidence(
            True, ("e1",), "IDENTIFIED_NOT_VERIFIED"
        )
        self.assertEqual(result.status, "FORMAL_VALID_EVIDENCE_UNVERIFIED")
        self.assertFalse(result.fact_claim)
        self.assertIn("evidence_identified_but_not_verified", result.findings)

    def test_external_support_remains_attributed_to_evidence_system(self):
        result = separate_formal_and_evidence(
            True, ("e1",), "EXTERNAL_SUPPORT_REPORTED"
        )
        self.assertEqual(result.status, "FORMAL_VALID_EXTERNAL_SUPPORT_REPORTED")
        self.assertFalse(result.fact_claim)
        self.assertIn("support_reported_by_evidence_system", result.findings)

    def test_invalid_formal_result_does_not_become_supported(self):
        result = separate_formal_and_evidence(
            False, ("e1",), "EXTERNAL_SUPPORT_REPORTED"
        )
        self.assertEqual(result.status, "FORMAL_REJECTED")
        self.assertFalse(result.fact_claim)

    def test_duplicate_or_unknown_evidence_rejected(self):
        with self.assertRaisesRegex(EvidenceSeparationRejected, "duplicate_evidence_ids"):
            separate_formal_and_evidence(True, ("e1", "e1"))
        with self.assertRaisesRegex(EvidenceSeparationRejected, "unknown_evidence_state"):
            separate_formal_and_evidence(True, ("e1",), "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
