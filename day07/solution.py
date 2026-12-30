"""Advent of Code 2026 Day 7, Part One: resolve the SHOVEL location."""

from fractions import Fraction
import re
import sys


_AT = re.compile(r"([A-Z]+) is at ([+-]?\d+),([+-]?\d+)")
_FROM = re.compile(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)")
_BETWEEN = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


def _coordinate(value: Fraction) -> str:
    """Format an exact dyadic coordinate without rounding."""
    if value.denominator == 1:
        return str(value.numerator)
    places = value.denominator.bit_length() - 1
    scaled = abs(value.numerator) * 5**places
    digits = str(scaled).zfill(places + 1)
    return ("-" if value < 0 else "") + digits[:-places] + "." + digits[-places:].rstrip("0")


def solve(text: str) -> str:
    """Return the comma-separated coordinates of SHOVEL."""
    instructions = {}
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if match := _AT.fullmatch(line):
            name, x, y = match.groups()
            instruction = ("at", int(x), int(y))
        elif match := _FROM.fullmatch(line):
            name, x, y, parent = match.groups()
            instruction = ("from", int(x), int(y), parent)
        elif match := _BETWEEN.fullmatch(line):
            name, left, right = match.groups()
            instruction = ("between", left, right)
        else:
            raise ValueError(f"Invalid location instruction: {line!r}")
        if name in instructions:
            raise ValueError(f"Duplicate location: {name}")
        instructions[name] = instruction

    resolved = {}
    visiting = set()
    stack = [("SHOVEL", False)]
    while stack:
        name, finish = stack.pop()
        if name in resolved:
            continue
        if name not in instructions:
            raise ValueError(f"Undefined location: {name}")
        instruction = instructions[name]
        kind = instruction[0]
        if finish:
            if kind == "at":
                resolved[name] = (Fraction(instruction[1]), Fraction(instruction[2]))
            elif kind == "from":
                x, y = resolved[instruction[3]]
                resolved[name] = (x + instruction[1], y + instruction[2])
            else:
                x1, y1 = resolved[instruction[1]]
                x2, y2 = resolved[instruction[2]]
                resolved[name] = ((x1 + x2) / 2, (y1 + y2) / 2)
            visiting.remove(name)
        else:
            if name in visiting:
                raise ValueError(f"Cyclic location dependency: {name}")
            visiting.add(name)
            stack.append((name, True))
            parents = (() if kind == "at" else (instruction[3],) if kind == "from"
                       else instruction[1:])
            for parent in reversed(parents):
                stack.append((parent, False))
    x, y = resolved["SHOVEL"]
    return f"{_coordinate(x)},{_coordinate(y)}"


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
