"""Part One examples and boundary tests for Day 8."""

import unittest
import tracemalloc

from solution import solve


class Day08Tests(unittest.TestCase):
    def test_official_example(self):
        text = "Seed: abcde\nPassword start: 60\nPassword length: 8\n"
        self.assertEqual(solve(text), "dceacbed")

    def test_seed_needs_no_extension(self):
        self.assertEqual(solve("Seed: abcde\nPassword start: 2\nPassword length: 3\n"), "bcd")

    def test_first_append_and_boundary_crossing(self):
        self.assertEqual(solve("Seed: abcde\nPassword start: 5\nPassword length: 3\n"), "eac")

    def test_one_based_start(self):
        self.assertEqual(solve("Seed: abcde\nPassword start: 1\nPassword length: 1\n"), "a")

    def test_invalid_start(self):
        with self.assertRaisesRegex(ValueError, "must be positive"):
            solve("Seed: abcde\nPassword start: 0\nPassword length: 3\n")

    def test_one_late_character_uses_bounded_memory(self):
        tracemalloc.start()
        try:
            self.assertEqual(
                solve("Seed: aaaaa\nPassword start: 2000000\nPassword length: 1\n"), "a"
            )
            _, peak = tracemalloc.get_traced_memory()
            self.assertLess(peak, 2_000_000)
        finally:
            tracemalloc.stop()

    def test_too_short_seed_for_requested_position(self):
        with self.assertRaisesRegex(ValueError, "too short"):
            solve("Seed: a\nPassword start: 3\nPassword length: 1\n")


if __name__ == "__main__":
    unittest.main()
