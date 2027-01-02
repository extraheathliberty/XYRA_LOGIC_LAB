"""Focused Layer 3 consumer-contract tests."""
import unittest

from xyra_logic.consumer_contract import (
    ALGORITHM_LAB_CONTRACT, ConsumerContractRejected, get_consumer_contract,
)


class TestConsumerContract003(unittest.TestCase):
    def test_algorithm_lab_contract_is_admitted(self):
        contract = get_consumer_contract("ALGORITHM_LAB")
        self.assertEqual(contract, ALGORITHM_LAB_CONTRACT)
        self.assertEqual(contract.result_mode, "ADVISORY_ONLY")
        self.assertFalse(contract.action_authorized)
        self.assertEqual(contract.evidence_owner, "EVIDENCE_SYSTEM")
        self.assertEqual(contract.formal_authority, "FORMAL_VALIDATION_ONLY")

    def test_request_shape_is_exact(self):
        ALGORITHM_LAB_CONTRACT.validate_request_fields((
            "schema", "consumer", "premises", "proposition", "evidence_ids",
        ))
        with self.assertRaisesRegex(ConsumerContractRejected, "request_fields_not_admitted"):
            ALGORITHM_LAB_CONTRACT.validate_request_fields((
                "schema", "consumer", "premises", "proposition",
            ))

    def test_result_boundary_is_fail_closed(self):
        ALGORITHM_LAB_CONTRACT.validate_result_boundary(
            "ADVISORY_ONLY", False, False
        )
        for result in (("COMMAND", False, False), ("ADVISORY_ONLY", True, False),
                       ("ADVISORY_ONLY", False, True)):
            with self.subTest(result=result):
                with self.assertRaises(ConsumerContractRejected):
                    ALGORITHM_LAB_CONTRACT.validate_result_boundary(*result)

    def test_unknown_consumer_is_not_admitted(self):
        with self.assertRaisesRegex(ConsumerContractRejected, "consumer_contract_not_admitted"):
            get_consumer_contract("UNREGISTERED_LAB")


if __name__ == "__main__":
    unittest.main()
