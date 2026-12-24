"""Advent of Code 2026, day 3, part one: count lit-corner squares."""

import sys


def solve(text: str) -> int:
    rows = text.splitlines()
    if not rows:
        return 0

    width = len(rows[0])
    if any(len(row) != width or set(row) - {"#", "."} for row in rows):
        raise ValueError("Expected a rectangular grid containing only # and .")

    count = 0
    for side in range(1, min(len(rows), width)):
        for top in range(len(rows) - side):
            for left in range(width - side):
                if (rows[top][left] == rows[top][left + side] ==
                        rows[top + side][left] == rows[top + side][left + side] == "#"):
                    count += 1
    return count


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
