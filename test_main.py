"""Validate the entry line against the bounty gate rules."""

import unittest

from main import LINE, MAX_CHARACTERS, validate


class EntryLineTest(unittest.TestCase):
    def test_line_within_limit(self) -> None:
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), MAX_CHARACTERS)

    def test_line_is_single_and_non_blank(self) -> None:
        self.assertEqual(validate(LINE), LINE)
        self.assertNotIn("\n", LINE)

    def test_validate_rejects_overlong_line(self) -> None:
        with self.assertRaises(ValueError):
            validate("x" * (MAX_CHARACTERS + 1))

    def test_validate_rejects_blank_line(self) -> None:
        with self.assertRaises(ValueError):
            validate("   ")

    def test_validate_rejects_surrounding_whitespace(self) -> None:
        with self.assertRaises(ValueError):
            validate(" " + LINE)

    def test_validate_rejects_line_without_resolution(self) -> None:
        with self.assertRaises(ValueError):
            validate("I woke at five; then I went straight back to sleep.")


if __name__ == "__main__":
    unittest.main()
