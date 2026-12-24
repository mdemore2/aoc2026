"""Advent of Code 2026 Day 1, Part One."""

from collections import Counter
import sys


def solve(text: str) -> int:
    counts = Counter(int(token) for token in text.split())
    top_three = counts.most_common(3)
    if len(top_three) < 3:
        raise ValueError("need at least three distinct IDs")
    return top_three[0][0] * top_three[1][0] * top_three[2][0]


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
