import subprocess
import sys
import unittest
from pathlib import Path

from day04.solution import solve


class SolveTests(unittest.TestCase):
    def test_official_six_barcode_example(self):
        barcodes = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""
        self.assertEqual(solve(barcodes), 16)

    def test_official_individual_costs(self):
        for barcode, expected in (("rgbrgbrgbr", 3), ("?rv", 2),
                                  ("o??v???y", 5), ("??bg?v??", 4),
                                  ("??b?????", 1), ("???", 1)):
            with self.subTest(barcode=barcode):
                self.assertEqual(solve(barcode + "\n"), expected)

    def test_period_need_not_divide_barcode_length(self):
        self.assertEqual(solve("rgbrg\n"), 3)

    def test_unknown_positions_can_use_different_colors(self):
        self.assertEqual(solve("r??g?\n"), 2)

    def test_conflicting_positions_force_longer_period(self):
        self.assertEqual(solve("roy\n"), 3)

    def test_empty_input_and_single_bar(self):
        self.assertEqual(solve(""), 0)
        self.assertEqual(solve("v\n"), 1)

    def test_invalid_color(self):
        with self.assertRaises(ValueError):
            solve("r#\n")

    def test_cli_reads_stdin(self):
        script = Path(__file__).with_name("solution.py")
        result = subprocess.run([sys.executable, str(script)], input="?rv\n???\n",
                                text=True, capture_output=True, check=True)
        self.assertEqual(result.stdout, "3\n")


if __name__ == "__main__":
    unittest.main()
