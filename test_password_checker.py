import unittest

from password_checker import check_password


class TestPasswordChecker(unittest.TestCase):
    def test_common_password_is_very_weak(self):
        score, label, _ = check_password("password")
        self.assertEqual(score, 0)
        self.assertEqual(label, "Very Weak")

    def test_short_password_is_weak(self):
        score, _, feedback = check_password("Ab1")
        self.assertLessEqual(score, 3)
        self.assertTrue(feedback)

    def test_strong_password(self):
        score, label, feedback = check_password("T7#kPm9!Qz4$")
        self.assertGreaterEqual(score, 5)
        self.assertEqual(feedback, [])

    def test_repeated_characters_penalised(self):
        with_repeat, _, _ = check_password("Hello!!!World1")
        without_repeat, _, _ = check_password("Hello!x?World1")
        self.assertLess(with_repeat, without_repeat)

    def test_sequence_gives_feedback(self):
        _, _, feedback = check_password("Abc123xyz!Q")
        self.assertTrue(any("sequences" in tip for tip in feedback))


if __name__ == "__main__":
    unittest.main()
