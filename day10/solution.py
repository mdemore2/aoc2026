"""Shortest paths and minimum-cost robot-to-shelter assignment per region."""

from collections import deque
from math import prod
import sys


def _min_assignment(costs: list[list[int | None]]) -> int:
    """Rectangular Hungarian algorithm (one distinct shelter per robot)."""
    n = len(costs)
    m = len(costs[0])
    infinity = 10**18
    u = [0] * (n + 1)
    v = [0] * (m + 1)
    match = [0] * (m + 1)
    for robot in range(1, n + 1):
        match[0] = robot
        minimum = [infinity] * (m + 1)
        predecessor = [0] * (m + 1)
        used = [False] * (m + 1)
        column = 0
        while True:
            used[column] = True
            current = match[column]
            delta, next_column = infinity, 0
            for j in range(1, m + 1):
                if used[j]:
                    continue
                distance = costs[current - 1][j - 1]
                reduced = (distance if distance is not None else infinity) - u[current] - v[j]
                if reduced < minimum[j]:
                    minimum[j] = reduced
                    predecessor[j] = column
                if minimum[j] < delta:
                    delta, next_column = minimum[j], j
            if delta >= infinity:
                raise ValueError('robots cannot all reach distinct shelters')
            for j in range(m + 1):
                if used[j]:
                    u[match[j]] += delta
                    v[j] -= delta
                else:
                    minimum[j] -= delta
            column = next_column
            if match[column] == 0:
                break
        while column:
            previous = predecessor[column]
            match[column] = match[previous]
            column = previous
    total = 0
    for shelter in range(1, m + 1):
        if match[shelter]:
            distance = costs[match[shelter] - 1][shelter - 1]
            if distance is None:
                raise ValueError('robots cannot all reach distinct shelters')
            total += distance
    return total


def _region_cost(rows: list[str]) -> int:
    width = len(rows[0])
    if not width or any(len(row) != width for row in rows):
        raise ValueError('region must be rectangular')
    if any(tile not in '.#@S' for row in rows for tile in row):
        raise ValueError('unknown region tile')
    robots = [(y, x) for y, row in enumerate(rows) for x, tile in enumerate(row) if tile == '@']
    shelters = [(y, x) for y, row in enumerate(rows) for x, tile in enumerate(row) if tile == 'S']
    if len(robots) > len(shelters):
        raise ValueError('not enough shelters')
    if not robots:
        return 0
    height = len(rows)
    costs = []
    for start in robots:
        distance = {start: 0}
        pending = deque([start])
        while pending:
            y, x = pending.popleft()
            for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                neighbor = ny, nx
                if (0 <= ny < height and 0 <= nx < width
                        and rows[ny][nx] != '#' and neighbor not in distance):
                    distance[neighbor] = distance[(y, x)] + 1
                    pending.append(neighbor)
        costs.append([distance.get(shelter) for shelter in shelters])
    return _min_assignment(costs)


def solve(text: str) -> int:
    """Multiply the minimum move counts for the blank-line-separated regions."""
    regions = []
    region = []
    for line in text.splitlines():
        if line.strip():
            region.append(line)
        elif region:
            regions.append(region)
            region = []
    if region:
        regions.append(region)
    if not regions:
        raise ValueError('no regions')
    return prod(_region_cost(region) for region in regions)


if __name__ == '__main__':
    print(solve(sys.stdin.read()))
