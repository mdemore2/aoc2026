"""Smoke tests for running a day's solver with a personal input file."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).parent


class RunnerTests(unittest.TestCase):
    def test_default_input_path_inside_day_folder(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "day01").mkdir()
            shutil.copy(ROOT / "run.py", root / "run.py")
            shutil.copy(ROOT / "day01/solution.py", root / "day01/solution.py")
            (root / "day01/input.txt").write_text("1\n1\n2\n2\n3\n3\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(root / "run.py"), "1"],
                cwd=root, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, "6\n")

    def test_explicit_input_path(self):
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "my-input.txt"
            input_path.write_text("1\n1\n2\n2\n3\n3\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "run.py"), "1", "--input", str(input_path)],
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, "6\n")

    def test_missing_input_has_actionable_message(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "run.py"), "1", "--input", "/nonexistent/aoc2026-input.txt"],
            capture_output=True, text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("day01/input.txt", result.stderr)

    def test_invalid_day_is_rejected(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "run.py"), "13"], capture_output=True, text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("1..12", result.stderr)


if __name__ == "__main__":
    unittest.main()
