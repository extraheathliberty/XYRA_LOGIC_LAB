"""Focused pre-assurance readiness tests."""
import unittest

from xyra_logic.assurance_preflight import (
    AssurancePreflightRejected, REQUIRED_ARTIFACTS, prepare_preflight,
)


class TestAssurancePreflight007(unittest.TestCase):
    def test_current_package_is_not_ready(self):
        result = prepare_preflight(frozenset({"gate_09_closeout"}))
        self.assertEqual(result.status, "NOT_READY")
        self.assertIn("real_algo_corpus_receipts", result.missing_artifacts)
        self.assertIn("central_control_binding_receipts", result.missing_artifacts)
        self.assertFalse(result.assurance_started)

    def test_complete_inventory_only_becomes_ready_for_authorization(self):
        result = prepare_preflight(REQUIRED_ARTIFACTS)
        self.assertEqual(result.status, "READY_FOR_HUMAN_AUTHORIZATION")
        self.assertFalse(result.assurance_started)
        self.assertFalse(result.attestor_appointed)

    def test_unknown_artifact_rejected(self):
        with self.assertRaisesRegex(AssurancePreflightRejected, "unknown_assurance_artifact"):
            prepare_preflight(frozenset({"invented_receipt"}))

    def test_assurance_start_or_attestor_is_rejected(self):
        for field in ("assurance_started", "attestor_appointed"):
            with self.subTest(field=field):
                kwargs = {field: True}
                with self.assertRaisesRegex(AssurancePreflightRejected, "assurance_boundary_breached"):
                    prepare_preflight(frozenset(), **kwargs)


if __name__ == "__main__":
    unittest.main()
