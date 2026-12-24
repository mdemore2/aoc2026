import subprocess
import sys
import unittest
from pathlib import Path

from day03.solution import solve


class SolveTests(unittest.TestCase):
    def test_official_filled_grid_example(self):
        self.assertEqual(solve("#####\n" * 5), 30)

    def test_official_five_square_example(self):
        self.assertEqual(solve("#.#.#\n.....\n#.#.#\n.....\n#.#.#\n"), 5)

    def test_only_corners_matter(self):
        self.assertEqual(solve("#.#\n.#.\n#.#\n"), 1)

    def test_narrow_or_empty_grid(self):
        self.assertEqual(solve(""), 0)
        self.assertEqual(solve("#\n#\n#\n"), 0)
        self.assertEqual(solve("...\n...\n"), 0)

    def test_non_square_rectangle(self):
        self.assertEqual(solve("#.#.\n....\n#.#.\n"), 1)

    def test_invalid_grid(self):
        for grid in ("##\n#\n", "#x\n##\n"):
            with self.subTest(grid=grid), self.assertRaises(ValueError):
                solve(grid)

    def test_cli_reads_stdin(self):
        script = Path(__file__).with_name("solution.py")
        result = subprocess.run([sys.executable, str(script)], input="##\n##\n",
                                text=True, capture_output=True, check=True)
        self.assertEqual(result.stdout, "1\n")


if __name__ == "__main__":
    unittest.main()
