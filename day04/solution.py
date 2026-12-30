"""Advent of Code 2026, day 4, part one: sum shortest barcode periods."""

import sys


def shortest_period(barcode: str) -> int:
    """Find the smallest repeating template consistent with known bars."""
    if not barcode or set(barcode) - {"r", "o", "y", "g", "b", "v", "?"}:
        raise ValueError("Expected a nonempty barcode containing only r, o, y, g, b, v and ?")

    for period in range(1, len(barcode) + 1):
        template = {}
        for index, symbol in enumerate(barcode):
            if symbol == "?":
                continue
            position = index % period
            if position in template and template[position] != symbol:
                break
            template[position] = symbol
        else:
            return period
    raise AssertionError("The full barcode is always a valid period")


def solve(text: str) -> int:
    return sum(shortest_period(line) for line in text.splitlines())


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
