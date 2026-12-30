"""Part One tests for Day 5 (public example and boundary behavior)."""

import unittest

from day05.solution import solve


class MicrowaveTests(unittest.TestCase):
    def test_official_example(self):
        self.assertEqual(solve("[9] [*9] [/2] [1->9] [oct] [bksp]"), 4268)

    def test_no_buttons_only_initial_zero(self):
        self.assertEqual(solve("  \n"), 0)

    def test_append_three_presses_and_count_once(self):
        self.assertEqual(solve("[2]"), 2 + 22 + 222)

    def test_replace_zero_on_initial_screen(self):
        self.assertEqual(solve("[0->8]"), 8)

    def test_octal_conversion_uses_decimal_digits_of_octal(self):
        self.assertEqual(solve("[8] [oct]"), 1244)

    def test_backspace_single_digit_is_zero(self):
        self.assertEqual(solve("[7] [bksp]"), 861)

    def test_division_rounds_down(self):
        self.assertEqual(solve("[5] [/2]"), 670)

    def test_zero_multiplier_and_division_do_not_add_values(self):
        self.assertEqual(solve("[*3] [/2] [bksp]"), 0)

    def test_replacement_preserves_displayed_leading_zeroes(self):
        self.assertEqual(solve("[10] [1->0] [0->2]"), 126120)

    def test_malformed_button_rejected(self):
        with self.assertRaises(ValueError):
            solve("[3] [oops]")

    def test_zero_divisor_rejected(self):
        with self.assertRaises(ValueError):
            solve("[/0]")


if __name__ == "__main__":
    unittest.main()
