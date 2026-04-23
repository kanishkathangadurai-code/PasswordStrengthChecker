"""
Tests for Password Strength Checker
Run: python test_checker.py
"""

import unittest
from checker import check_password


class TestPasswordStrength(unittest.TestCase):

    # ── Weak passwords ────────────────────────
    def test_very_weak_short(self):
        r = check_password("abc")
        self.assertLessEqual(r["score"], 2)
        self.assertEqual(r["verdict"], "Weak")

    def test_weak_no_variety(self):
        r = check_password("abcdefgh")
        self.assertLessEqual(r["score"], 2)

    # ── Medium passwords ──────────────────────
    def test_medium_mixed_case(self):
        r = check_password("Abcdefgh")
        self.assertEqual(r["score"], 3)

    def test_medium_with_number(self):
        r = check_password("Abcdef12")
        self.assertEqual(r["score"], 4)

    # ── Strong passwords ──────────────────────
    def test_strong_all_five(self):
        r = check_password("Abcdef1@")
        self.assertEqual(r["score"], 5)
        self.assertEqual(r["verdict"], "Strong")

    def test_very_strong_long(self):
        r = check_password("SecurePass@1234")
        self.assertEqual(r["score"], 5)
        self.assertEqual(r["verdict"], "Very Strong")

    # ── Individual checks ─────────────────────
    def test_length_check(self):
        self.assertFalse(check_password("Abc1@")["checks"]["length"])
        self.assertTrue(check_password("Abcdef1@")["checks"]["length"])

    def test_uppercase_check(self):
        self.assertFalse(check_password("abcdef1@")["checks"]["uppercase"])
        self.assertTrue(check_password("Abcdef1@")["checks"]["uppercase"])

    def test_lowercase_check(self):
        self.assertFalse(check_password("ABCDEF1@")["checks"]["lowercase"])
        self.assertTrue(check_password("Abcdef1@")["checks"]["lowercase"])

    def test_number_check(self):
        self.assertFalse(check_password("Abcdef!@")["checks"]["number"])
        self.assertTrue(check_password("Abcdef1@")["checks"]["number"])

    def test_symbol_check(self):
        self.assertFalse(check_password("Abcdef12")["checks"]["symbol"])
        self.assertTrue(check_password("Abcdef1@")["checks"]["symbol"])

    # ── Tips ─────────────────────────────────
    def test_tips_given_for_weak(self):
        r = check_password("abc")
        self.assertGreater(len(r["tips"]), 0)

    def test_no_tips_for_strong(self):
        r = check_password("SecurePass@1234")
        self.assertEqual(len(r["tips"]), 0)

    # ── Edge cases ────────────────────────────
    def test_empty_password(self):
        r = check_password("")
        self.assertEqual(r["score"], 0)

    def test_score_max_5(self):
        r = check_password("Aa1@Aa1@Aa1@")
        self.assertLessEqual(r["score"], 5)

    def test_score_min_0(self):
        r = check_password("")
        self.assertGreaterEqual(r["score"], 0)


if __name__ == "__main__":
    print("\n🔐 Running Password Strength Tests...\n")
    unittest.main(verbosity=2)
