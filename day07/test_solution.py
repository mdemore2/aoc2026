"""Part One examples and boundary tests for Day 7."""

import unittest

from solution import solve


class Day07Tests(unittest.TestCase):
    def test_official_example(self):
        text = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""
        self.assertEqual(solve(text), "10185,13797")

    def test_unrelated_instructions_do_not_affect_shovel(self):
        text = "SHOVEL is +2,-3 from BASE\nOTHER is +5,+6 from MISSING\nBASE is at -5,+9\n"
        self.assertEqual(solve(text), "-3,6")

    def test_nested_midpoints_remain_exact(self):
        text = "SHOVEL is between B and A\nA is at 0,0\nB is between A and C\nC is at 1,-1\n"
        self.assertEqual(solve(text), "0.25,-0.25")

    def test_same_parent_twice_is_allowed(self):
        self.assertEqual(solve("SHOVEL is between A and A\nA is at 4,8\n"), "4,8")

    def test_missing_dependency_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Undefined location: A"):
            solve("SHOVEL is +1,+2 from A\n")

    def test_cycle_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Cyclic location dependency"):
            solve("SHOVEL is between A and B\nA is +1,+0 from SHOVEL\nB is at 0,0\n")

    def test_duplicate_name_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Duplicate location"):
            solve("SHOVEL is at 1,2\nSHOVEL is at 3,4\n")


if __name__ == "__main__":
    unittest.main()
