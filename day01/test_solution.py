"""Day 1 Part One tests; run from this folder with python3 -m unittest -v."""

import unittest

from solution import solve


class SolveTests(unittest.TestCase):
    def test_official_example(self):
        sample = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""
        self.assertEqual(solve(sample), 186276)

    def test_fewer_than_three_distinct_ids(self):
        with self.assertRaisesRegex(ValueError, "three distinct"):
            solve("4\n4\n9\n")

    def test_counts_not_numeric_order_with_extra_whitespace(self):
        self.assertEqual(solve(" 2\n  2  3\n3\n3\n5\n5\n7\n"), 30)

    def test_invalid_id(self):
        with self.assertRaises(ValueError):
            solve("1\n2\nnot-an-id\n3\n")

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            solve("")


if __name__ == "__main__":
    unittest.main()
