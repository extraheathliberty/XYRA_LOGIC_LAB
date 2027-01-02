"""Focused Layer 5 Central Control readiness tests."""
import unittest

from xyra_logic.cc_binding_readiness import (
    BindingPreparationRejected, BindingReadiness, REQUIRED_DEPENDENCIES,
    validate_preparation,
)


class TestCCBindingReadiness005(unittest.TestCase):
    def readiness(self):
        return BindingReadiness(
            capability_id="CC-LOGIC-PIPE-003C",
            consumer="ALGORITHM_LAB",
            logic_schema="xyra-logic-assurance-v1",
            contract_version="003C-G09-CANDIDATE",
            outstanding_dependencies=REQUIRED_DEPENDENCIES,
        )

    def test_preparation_record_is_valid_without_live_claims(self):
        self.assertEqual(validate_preparation(self.readiness()), self.readiness())

    def test_missing_dependency_rejected(self):
        missing = frozenset(set(REQUIRED_DEPENDENCIES) - {"two_lab_receipts"})
        record = self.readiness().__class__(**{
            **self.readiness().__dict__, "outstanding_dependencies": missing
        })
        with self.assertRaisesRegex(BindingPreparationRejected, "incomplete_preparation_record"):
            validate_preparation(record)

    def test_unknown_dependency_rejected(self):
        record = self.readiness().__class__(**{
            **self.readiness().__dict__,
            "outstanding_dependencies": REQUIRED_DEPENDENCIES | {"invented_route"},
        })
        with self.assertRaisesRegex(BindingPreparationRejected, "unknown_dependency"):
            validate_preparation(record)

    def test_live_or_production_claim_rejected(self):
        for field in ("live_route", "production_admitted", "assurance_complete"):
            with self.subTest(field=field):
                record = self.readiness().__class__(**{
                    **self.readiness().__dict__, field: True
                })
                with self.assertRaisesRegex(BindingPreparationRejected, "unauthorized_state_claim"):
                    validate_preparation(record)


if __name__ == "__main__":
    unittest.main()
