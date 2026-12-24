"""Advent of Code 2026 Day 8, Part One: extract the snail-code password."""

import re
import sys


_SEED = re.compile(r"Seed: ([a-zA-Z]+)")
_START = re.compile(r"Password start: (\d+)")
_LENGTH = re.compile(r"Password length: (\d+)")


def solve(text: str) -> str:
    """Extend the code only as far as the requested 1-based password range."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if len(lines) != 3:
        raise ValueError("Expected Seed, Password start and Password length lines")
    seed = _SEED.fullmatch(lines[0])
    start = _START.fullmatch(lines[1])
    length = _LENGTH.fullmatch(lines[2])
    if seed is None or start is None or length is None:
        raise ValueError("Invalid snail-code input")
    first, count = int(start[1]), int(length[1])
    if first < 1 or count < 1:
        raise ValueError("Password start and length must be positive")

    end = first - 1 + count
    code = list(seed[1])
    step = 1
    while len(code) < end:
        if len(code) < 2 * step - 1:
            raise ValueError("Seed is too short to extend this far")
        code.extend(reversed(code[step - 1 : 2 * step - 1]))
        step += 1
    return "".join(code[first - 1 : end])


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
