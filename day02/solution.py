"""Advent of Code 2026 Day 2, Part One."""

import sys


WAYPOINTS = "roygbv"


def solve(text: str) -> int:
    position = distance = 0
    for instruction in text.strip():
        next_position = WAYPOINTS.index(instruction)
        step = (next_position - position) % len(WAYPOINTS) or len(WAYPOINTS)
        distance += step
        position = next_position
    return distance


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
