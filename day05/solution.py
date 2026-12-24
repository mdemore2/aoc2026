"""Advent of Code 2026 Day 5, Part One: reachable microwave values."""

import re
import sys


_BUTTONS = re.compile(r"(?:\s*\[[^\[\]]*\])*\s*", re.ASCII)
_TOKEN = re.compile(r"\[([^\[\]]*)\]")
_REPLACE = re.compile(r"(\d+)->(\d+)\Z")
_NUMBER = re.compile(r"\d+\Z")


def _buttons(text: str) -> list[tuple[str, str, str]]:
    if _BUTTONS.fullmatch(text) is None:
        raise ValueError("expected bracketed buttons separated by whitespace")
    buttons = []
    for label in _TOKEN.findall(text):
        if label in ("oct", "bksp"):
            buttons.append((label, "", ""))
        elif match := _REPLACE.fullmatch(label):
            buttons.append(("replace", *match.groups()))
        elif _NUMBER.fullmatch(label):
            buttons.append(("append", label, ""))
        elif label.startswith(("*", "/")) and _NUMBER.fullmatch(label[1:]):
            if label[0] == "/" and int(label[1:]) == 0:
                raise ValueError("division by zero button")
            buttons.append((label[0], label[1:], ""))
        else:
            raise ValueError(f"invalid button: [{label}]")
    return buttons


def _press(value: int, button: tuple[str, str, str]) -> int:
    kind, a, b = button
    if kind == "append":
        return int((str(value) if value else "") + a)
    if kind == "*":
        return value * int(a)
    if kind == "/":
        return value // int(a)
    if kind == "replace":
        return int(str(value).replace(a, b))
    if kind == "oct":
        return int(format(value, "o"))
    return value // 10  # bksp


def solve(text: str) -> int:
    """Sum distinct values reachable in zero through three button presses."""
    buttons = _buttons(text)
    reached = {0}
    frontier = {0}
    for _ in range(3):
        frontier = {_press(value, button) for value in frontier for button in buttons}
        reached.update(frontier)
    return sum(reached)


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
