"""Layer 6 receipt contract and Node 15 fail-closed preparation tests."""
from dataclasses import replace
from hashlib import sha256
import unittest

from xyra_logic.bidirectional_qualification import (
    StagedBidirectionalPair, IntegrationReceipt, IntegrationRejected,
    qualify_bidirectional_pair, stage_bidirectional_pair, validate_receipt_shape,
)


REQUEST = b'{"fixture":"synthetic-request"}'
RESULT = b'{"fixture":"synthetic-result"}'


class TestBidirectionalQualification006(unittest.TestCase):
    def pair(self, provenance="SYNTHETIC_FIXTURE", **changes):
        base = dict(
            correlation_id="corr-001",
            request_digest=sha256(REQUEST).hexdigest(),
            result_digest=sha256(RESULT).hexdigest(),
            status="RECEIVED", provenance_class=provenance,
            live_binding=False, retained=True,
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
                outbound = replace(outbound, **{key.removeprefix("outbound_"): value})
            else:
                inbound = replace(inbound, **{key.removeprefix("inbound_"): value})
        return outbound, inbound

    def stage(self, pair=None, **changes):
        copies = dict(sent_request=REQUEST, received_request=REQUEST,
                      logic_result=RESULT, returned_result=RESULT)
        copies.update(changes)
        return stage_bidirectional_pair(*(pair or self.pair()), **copies)

    def asserted_live_pair(self, **changes):
        flags = dict(outbound_live_binding=True, inbound_live_binding=True)
        flags.update(changes)
        return self.pair(provenance="REAL_LIVE_VERIFIED", **flags)

    def test_synthetic_pair_has_valid_shape_but_is_not_qualified(self):
        outbound, inbound = self.pair()
        validate_receipt_shape(outbound)
        validate_receipt_shape(inbound)
        with self.assertRaisesRegex(IntegrationRejected, "live_binding_required"):
            qualify_bidirectional_pair(outbound, inbound)

    def test_self_declared_live_verified_pair_cannot_qualify(self):
        pair = self.asserted_live_pair()
        self.assertIsInstance(self.stage(pair), StagedBidirectionalPair)
        with self.assertRaisesRegex(IntegrationRejected, "independent_transport_verification_required"):
            qualify_bidirectional_pair(*pair)

    def test_synthetic_pair_stages_exact_bytes_only(self):
        result = self.stage()
        self.assertIsInstance(result, StagedBidirectionalPair)
        self.assertEqual(result.correlation_id, "corr-001")
        self.assertEqual(result.request_digest, sha256(REQUEST).hexdigest())
        self.assertEqual(result.result_digest, sha256(RESULT).hexdigest())

    def test_correlation_mismatch_rejected(self):
        with self.assertRaisesRegex(IntegrationRejected, "correlation_mismatch"):
            self.stage(self.pair(inbound_correlation_id="corr-002"))

    def test_request_digest_mismatch_rejected(self):
        with self.assertRaisesRegex(IntegrationRejected, "request_digest_mismatch"):
            self.stage(self.pair(inbound_request_digest="a" * 64))

    def test_result_digest_mismatch_rejected(self):
        with self.assertRaisesRegex(IntegrationRejected, "result_digest_mismatch"):
            self.stage(self.pair(inbound_result_digest="b" * 64))

    def test_unmodified_result_is_required(self):
        with self.assertRaisesRegex(IntegrationRejected, "unmodified_result_required"):
            qualify_bidirectional_pair(*self.asserted_live_pair(inbound_unmodified_result=False))

    def test_direction_pair_rejected(self):
        outbound, inbound = self.pair()
        with self.assertRaisesRegex(IntegrationRejected, "direction_pair_mismatch"):
            self.stage((inbound, outbound))

    def test_participant_substitution_rejected(self):
        for field in ("outbound_sender", "inbound_receiver", "inbound_sender", "outbound_receiver"):
            with self.subTest(field=field):
                with self.assertRaisesRegex(IntegrationRejected, "participant_mismatch"):
                    self.stage(self.pair(**{field: "OTHER_LAB"}))

    def test_malformed_digests_rejected(self):
        for digest in ("short", "g" * 64, "A" * 64):
            with self.subTest(digest=digest):
                with self.assertRaisesRegex(IntegrationRejected, "invalid_sha256_digest"):
                    self.stage(self.pair(inbound_result_digest=digest))

    def test_non_boolean_flags_rejected(self):
        for field in ("outbound_live_binding", "inbound_retained", "inbound_unmodified_result"):
            for value in ("true", 1, None):
                with self.subTest(field=field, value=value):
                    with self.assertRaisesRegex(IntegrationRejected, "invalid_receipt_flag"):
                        self.stage(self.pair(**{field: value}))

    def test_blank_correlation_rejected(self):
        with self.assertRaisesRegex(IntegrationRejected, "missing_receipt_field"):
            self.stage(self.pair(inbound_correlation_id=" "))

    def test_unknown_provenance_rejected(self):
        with self.assertRaisesRegex(IntegrationRejected, "unknown_receipt_provenance"):
            self.stage(self.pair(provenance="INVENTED"))

    def test_nonreceived_status_rejected(self):
        with self.assertRaisesRegex(IntegrationRejected, "receipt_not_received"):
            self.stage(self.pair(inbound_status="PENDING"))

    def test_modified_request_bytes_rejected_even_if_claimed_hashes_match(self):
        with self.assertRaisesRegex(IntegrationRejected, "request_bytes_mismatch"):
            self.stage(received_request=REQUEST + b" ")

    def test_modified_result_bytes_rejected_even_if_claimed_unchanged(self):
        with self.assertRaisesRegex(IntegrationRejected, "result_bytes_mismatch"):
            self.stage(returned_result=RESULT + b" ")

    def test_matching_fabricated_request_digest_rejected(self):
        pair = self.pair(outbound_request_digest="a" * 64, inbound_request_digest="a" * 64)
        with self.assertRaisesRegex(IntegrationRejected, "request_digest_not_bound_to_bytes"):
            self.stage(pair)

    def test_matching_fabricated_result_digest_rejected(self):
        pair = self.pair(outbound_result_digest="b" * 64, inbound_result_digest="b" * 64)
        with self.assertRaisesRegex(IntegrationRejected, "result_digest_not_bound_to_bytes"):
            self.stage(pair)

    def test_absent_or_wrong_byte_type_rejected(self):
        for field in ("sent_request", "received_request", "logic_result", "returned_result"):
            for value in (b"", "text", bytearray(REQUEST)):
                with self.subTest(field=field, value=value):
                    with self.assertRaisesRegex(IntegrationRejected, "invalid_receipt_bytes"):
                        self.stage(**{field: value})

    def test_unverified_or_synthetic_cannot_qualify_even_with_live_flags(self):
        for provenance in ("UNVERIFIED", "SYNTHETIC_FIXTURE"):
            with self.subTest(provenance=provenance):
                pair = self.pair(provenance=provenance,
                                 outbound_live_binding=True, inbound_live_binding=True)
                with self.assertRaisesRegex(IntegrationRejected, "real_live_provenance_required"):
                    qualify_bidirectional_pair(*pair)

    def test_missing_retention_rejected(self):
        with self.assertRaisesRegex(IntegrationRejected, "paired_retention_required"):
            qualify_bidirectional_pair(*self.asserted_live_pair(inbound_retained=False))


if __name__ == "__main__":
    unittest.main()
