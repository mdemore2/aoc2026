"""Day 2 Part One tests; run from this folder with python3 -m unittest -v."""

import unittest

from solution import solve


class SolveTests(unittest.TestCase):
    def test_official_examples(self):
        for program, distance in (("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)):
            with self.subTest(program=program):
                self.assertEqual(solve(program), distance)

    def test_empty_program(self):
        self.assertEqual(solve("\n"), 0)

    def test_repeat_same_waypoint(self):
        self.assertEqual(solve("rr"), 12)

    def test_wraparound_to_previous_color(self):
        self.assertEqual(solve("v"), 5)

    def test_trailing_newline(self):
        self.assertEqual(solve("obbvb\n"), 16)

    def test_invalid_color(self):
        with self.assertRaises(ValueError):
            solve("rx")


if __name__ == "__main__":
    unittest.main()
