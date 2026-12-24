"""Focused Layer 6 paired receipt tests."""
import unittest

from xyra_logic.bidirectional_qualification import (
    BidirectionalQualification, IntegrationReceipt, IntegrationRejected,
    qualify_bidirectional_pair, validate_receipt_shape,
)


class TestBidirectionalQualification006(unittest.TestCase):
    def pair(self, provenance="SYNTHETIC_FIXTURE", **changes):
        base = dict(
            correlation_id="corr-001",
            request_digest="request-sha",
            result_digest="result-sha",
            status="RECEIVED",
            provenance_class=provenance,
            live_binding=False,
            retained=True,
        )
        outbound = IntegrationReceipt(
            direction="ALGO_TO_LOGIC", sender="ALGORITHM_LAB", receiver="LOGIC_LAB",
            unmodified_result=False, **base
        )
        inbound = IntegrationReceipt(
            direction="LOGIC_TO_ALGO", sender="LOGIC_LAB", receiver="ALGORITHM_LAB",
            unmodified_result=True, **base
        )
        for key, value in changes.items():
            if key.startswith("outbound_"):
                outbound = outbound.__class__(**{
                    **outbound.__dict__, key.removeprefix("outbound_"): value
                })
            else:
                inbound = inbound.__class__(**{
                    **inbound.__dict__, key.removeprefix("inbound_"): value
                })
        return outbound, inbound

    def test_synthetic_pair_has_valid_shape_but_is_not_qualified(self):
        outbound, inbound = self.pair()
        validate_receipt_shape(outbound)
        validate_receipt_shape(inbound)
        with self.assertRaisesRegex(IntegrationRejected, "live_binding_required"):
            qualify_bidirectional_pair(outbound, inbound)

    def test_live_verified_pair_rule_can_be_evaluated(self):
        outbound, inbound = self.pair(
            provenance="REAL_LIVE_VERIFIED",
            outbound_live_binding=True,
            inbound_live_binding=True,
        )
        result = qualify_bidirectional_pair(outbound, inbound)
        self.assertIsInstance(result, BidirectionalQualification)
        self.assertEqual(result.correlation_id, "corr-001")

    def test_correlation_mismatch_rejected(self):
        outbound, inbound = self.pair(inbound_correlation_id="corr-002")
        with self.assertRaisesRegex(IntegrationRejected, "correlation_mismatch"):
            qualify_bidirectional_pair(outbound, inbound)

    def test_digest_mismatch_rejected(self):
        outbound, inbound = self.pair(inbound_result_digest="different")
        with self.assertRaisesRegex(IntegrationRejected, "result_digest_mismatch"):
            qualify_bidirectional_pair(outbound, inbound)

    def test_unmodified_result_is_required(self):
        outbound, inbound = self.pair(
            provenance="REAL_LIVE_VERIFIED",
            outbound_live_binding=True,
            inbound_live_binding=True,
            inbound_unmodified_result=False,
        )
        with self.assertRaisesRegex(IntegrationRejected, "unmodified_result_required"):
            qualify_bidirectional_pair(outbound, inbound)


if __name__ == "__main__":
    unittest.main()
