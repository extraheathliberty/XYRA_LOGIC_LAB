"""Focused Layer 8 operational profile tests."""
import unittest

from xyra_logic.operational_profile import (
    OperationalProfileRejected, activate_profile, prepare_profile,
)


class TestOperationalProfile008(unittest.TestCase):
    def profile(self):
        return prepare_profile(
            "AIR-ALGO-001",
            "ALGORITHM_LAB",
            "formal-reasoning-consumer",
            frozenset({"REQUEST_FORMAL_VALIDATION", "RECEIVE_ADVISORY_RESULT",
                       "ESCALATE_UNCERTAINTY"}),
            "CENTRAL_CONTROL",
        )

    def test_profile_is_prepared_inactive(self):
        profile = self.profile()
        self.assertFalse(profile.active)
        self.assertFalse(profile.assurance_accepted)
        self.assertFalse(profile.human_authorized)

    def test_activation_fails_closed_before_acceptance(self):
        with self.assertRaisesRegex(OperationalProfileRejected,
                                    "assurance_and_human_authorization_required"):
            activate_profile(self.profile())

    def test_forbidden_operation_rejected(self):
        with self.assertRaisesRegex(OperationalProfileRejected, "operation_not_admitted"):
            prepare_profile("AIR-ALGO-001", "ALGORITHM_LAB", "role",
                            frozenset({"EXECUTE_COMMAND"}), "CENTRAL_CONTROL")

    def test_qualified_authorized_profile_can_be_activated_by_rule(self):
        profile = self.profile().__class__(**{
            **self.profile().__dict__,
            "assurance_accepted": True,
            "human_authorized": True,
        })
        active = activate_profile(profile)
        self.assertTrue(active.active)


if __name__ == "__main__":
    unittest.main()
