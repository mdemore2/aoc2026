"""Run one Advent of Code 2026 Part One solution with your own input."""

import argparse
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("day", type=int, help="event day (1..12)")
    parser.add_argument("--input", type=Path, help="input file (default: dayXX/input.txt)")
    args = parser.parse_args()
    if not 1 <= args.day <= 12:
        parser.error("day must be in 1..12")
    folder = ROOT / f"day{args.day:02d}"
    path = args.input or folder / "input.txt"
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        parser.error(f"input not found: {path}. Save your personal input as day{args.day:02d}/input.txt or pass --input PATH")
    solver_path = folder / "solution.py"
    if not solver_path.is_file():
        parser.error(f"solution not found: {solver_path}")
    spec = importlib.util.spec_from_file_location(f"aoc2026_day{args.day:02d}", solver_path)
    if spec is None or spec.loader is None:
        parser.error(f"could not load solution: {solver_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    print(module.solve(text))


if __name__ == "__main__":
    main()
