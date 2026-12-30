"""Advent of Code 2026 Day 6, Part One: center of an unlabeled grid graph."""

from collections import deque
from math import isqrt
import re
import sys


_LINE = re.compile(r"\s*(\d+)\s*-\s*(\d+(?:\s*,\s*\d+)*)?\s*\Z")


def _graph(text: str) -> dict[int, set[int]]:
    graph: dict[int, set[int]] = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        match = _LINE.fullmatch(line)
        if match is None:
            raise ValueError(f"invalid manual line: {line!r}")
        source = int(match[1])
        graph.setdefault(source, set())
        for token in (match[2] or "").split(","):
            if not token:
                continue
            target = int(token.strip())
            if source == target:
                raise ValueError("a light cannot connect to itself")
            graph[source].add(target)
            graph.setdefault(target, set()).add(source)
    if not graph:
        raise ValueError("empty instruction manual")
    return graph


def _distances(graph: dict[int, set[int]], start: int) -> dict[int, int]:
    distances = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)
    return distances


def solve(text: str) -> int:
    """Find the unique center from graph distances to the four corners."""
    graph = _graph(text)
    side = isqrt(len(graph))
    if side * side != len(graph) or side % 2 == 0:
        raise ValueError("the lights must form an odd square grid")
    if side == 1:
        return next(iter(graph))

    corners = [node for node, neighbors in graph.items() if len(neighbors) == 2]
    if len(corners) != 4 or sum(map(len, graph.values())) != 4 * side * (side - 1):
        raise ValueError("the connections do not form a square grid")
    distances = [_distances(graph, corner) for corner in corners]
    if any(len(found) != len(graph) for found in distances):
        raise ValueError("the grid is disconnected")
    radius = min(max(found[node] for found in distances) for node in graph)
    centers = [node for node in graph if max(found[node] for found in distances) == radius]
    if radius != side - 1 or len(centers) != 1:
        raise ValueError("the grid has no unique middle light")
    return centers[0]


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
