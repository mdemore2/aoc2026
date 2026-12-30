"""Part One tests for Day 6 (public example and graph boundaries)."""

import unittest

from day06.solution import solve


EXAMPLE = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def square_manual(side: int) -> str:
    """List each edge once, reversing alternate line directions."""
    lines = []
    for row in range(side):
        for col in range(side):
            node = row * side + col + 1
            for next_row, next_col in ((row + 1, col), (row, col + 1)):
                if next_row >= side or next_col >= side:
                    continue
                other = next_row * side + next_col + 1
                lines.append(f"{other}-{node}" if node % 2 else f"{node}-{other}")
    return "\n".join(reversed(lines))


class AirfieldTests(unittest.TestCase):
    def test_official_example(self):
        self.assertEqual(solve(EXAMPLE), 6)

    def test_larger_scrambled_five_by_five(self):
        self.assertEqual(solve(square_manual(5)), 13)

    def test_duplicate_reciprocal_edges_and_blank_lines(self):
        self.assertEqual(solve(EXAMPLE + "\n8-7\n6-1\n"), 6)

    def test_single_light(self):
        self.assertEqual(solve("42-\n"), 42)

    def test_even_square_has_no_single_middle_light(self):
        with self.assertRaises(ValueError):
            solve(square_manual(2))

    def test_incomplete_graph_is_rejected(self):
        with self.assertRaises(ValueError):
            solve("1-2\n3-4\n")

    def test_malformed_edge_is_rejected(self):
        with self.assertRaises(ValueError):
            solve("1:2\n")


if __name__ == "__main__":
    unittest.main()
