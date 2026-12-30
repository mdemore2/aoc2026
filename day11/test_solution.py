"""Independent Part One tests for Day 11 (stdlib only)."""

import subprocess
import sys
import unittest
from pathlib import Path

from solution import solve


EXAMPLE = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""


class Day11Tests(unittest.TestCase):
    def test_official_example(self):
        self.assertEqual(solve(EXAMPLE), 3545)

    def test_empty_program_preserves_item_number(self):
        self.assertEqual(solve("\n\n"), 2026)

    def test_conditions_use_accumulator_before_instruction(self):
        program = """acc = acc + 1 if acc > 2026
acc = acc + 1 if acc < 2027
acc = acc + 1 if acc < 2027
acc = 5000 - acc if acc > 2026
acc = acc + -3 if acc > 2972
"""
        self.assertEqual(solve(program), 2970)

    def test_negative_operand_and_strict_greater_than(self):
        self.assertEqual(solve("acc = -3 - acc\nacc = acc + -1 if acc > -2029\n"), -2029)

    def test_invalid_instruction_rejected(self):
        with self.assertRaises(ValueError):
            solve("acc = acc * 2")

    def test_cli_reads_stdin(self):
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("solution.py"))],
            input=EXAMPLE, text=True, capture_output=True, check=True,
        )
        self.assertEqual(result.stdout, "3545\n")


if __name__ == "__main__":
    unittest.main()
