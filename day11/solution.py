"""Advent of Code 2026 Day 11, Part One: run the instruction tape."""

import re
import sys


INSTRUCTION = re.compile(
    r"acc = (?:(acc) \+ (-?\d+)|(-?\d+) - acc)"
    r"(?: if acc ([<>]) (-?\d+))?"
)


def solve(text: str) -> int:
    """Run the tape from the item number 2026 and return the final accumulator."""
    acc = 2026
    for line_number, raw_line in enumerate(text.splitlines(), 1):
        line = raw_line.strip()
        if not line:
            continue
        match = INSTRUCTION.fullmatch(line)
        if match is None:
            raise ValueError(f"Invalid instruction on line {line_number}: {line!r}")
        plus, addend, minuend, operator, threshold = match.groups()
        if operator is not None:
            limit = int(threshold)
            if not (acc < limit if operator == "<" else acc > limit):
                continue
        acc = acc + int(addend) if plus is not None else int(minuend) - acc
    return acc


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
