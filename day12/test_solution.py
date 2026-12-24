"""Independent Part One tests for Day 12 (stdlib only)."""

import subprocess
import sys
import unittest
from pathlib import Path

from solution import solve


EXAMPLE = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##

Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##

Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##

Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""


class Day12Tests(unittest.TestCase):
    def test_official_example_eight_expansions(self):
        self.assertEqual(solve(EXAMPLE), 19472200)

    def test_official_example_without_further_expansion(self):
        self.assertEqual(solve(EXAMPLE, expansions=0), 40)

    def test_official_example_one_expansion_matches_explicit_bfs(self):
        # Independently verified by expanding the 125x125 grid and running BFS.
        self.assertEqual(solve(EXAMPLE, expansions=1), 222)

    def test_all_open_rooms_straight_path_after_two_expansions(self):
        text = 'Room "T":\n\nTTT\nTTT\nTTT\n\n#.#\n...\n#.#\n'
        self.assertEqual(solve(text, expansions=2), 80)

    def test_disconnected_crossing_raises(self):
        # Every small room has four doors but none connects to another.
        text = ('Room "T":\n\n' + 'TTTTT\n' * 5 +
                '\n##.##\n#####\n.#.#.\n#####\n##.##\n')
        with self.assertRaises(ValueError):
            solve(text, expansions=0)

    def test_one_tile_room_has_zero_length_crossing(self):
        text = 'Room "T":\n\nT\n\n.\n'
        self.assertEqual(solve(text, expansions=0), 0)

    def test_invalid_template_symbol_rejected(self):
        with self.assertRaises(ValueError):
            solve('Room "T":\n\nAT\nTA\n\n##\n##\n')

    def test_cli_reads_stdin(self):
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("solution.py"))],
            input=EXAMPLE, text=True, capture_output=True, check=True,
        )
        self.assertEqual(result.stdout, "19472200\n")


if __name__ == "__main__":
    unittest.main()
