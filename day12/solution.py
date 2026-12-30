"""Advent of Code 2026 Day 12, Part One: weighted room-door graphs."""

from collections import deque
import heapq
import re
import sys

# 0=west, 1=east, 2=north, 3=south; index runs down or across an edge.
WEST, EAST, NORTH, SOUTH = range(4)
INF = float("inf")
Port = tuple[int, int]  # (side, offset along that side)
Distances = dict[tuple[Port, Port], int]


def parse(text: str) -> tuple[dict[str, tuple[str, str]], int]:
    """Read each room's recursive and mundane square diagrams."""
    blocks = re.split(r'(?m)^Room "([^"\n])":\s*\n', text.strip())
    if len(blocks) < 3 or blocks[0].strip() or len(blocks) % 2 != 1:
        raise ValueError("Expected named room definitions")
    rooms = {}
    for name, body in zip(blocks[1::2], blocks[2::2]):
        diagrams = [part.strip().splitlines() for part in re.split(r"\n\s*\n", body.strip())]
        if len(diagrams) != 2:
            raise ValueError(f"Room {name}: expected recursive and mundane diagrams")
        recursive, mundane = diagrams
        side = len(recursive)
        if side < 1 or len(mundane) != side or any(len(row) != side for row in recursive + mundane):
            raise ValueError(f"Room {name}: diagrams must be equal square grids")
        if set("".join(mundane)) - {"#", "."}:
            raise ValueError(f"Room {name}: invalid mundane map character")
        rooms[name] = ("\n".join(recursive), "\n".join(mundane))
    if "T" not in rooms:
        raise ValueError("Missing starting room T")
    dimensions = {len(recursive.splitlines()) for recursive, _ in rooms.values()}
    if len(dimensions) != 1:
        raise ValueError("Inconsistent room sizes")
    for recursive, _ in rooms.values():
        if set(recursive.replace("\n", "")) - rooms.keys():
            raise ValueError("Undefined room in recursive map")
    return rooms, dimensions.pop()


def mundane_graph(grid: str) -> Distances:
    """Shortest distances among the boundary openings of a mundane room."""
    rows = grid.splitlines()
    n = len(rows)
    doors = {}
    for side, coordinates in (
        (WEST, ((r, 0) for r in range(n))),
        (EAST, ((r, n - 1) for r in range(n))),
        (NORTH, ((0, c) for c in range(n))),
        (SOUTH, ((n - 1, c) for c in range(n))),
    ):
        for index, (r, c) in enumerate(coordinates):
            if rows[r][c] == ".":
                doors[(side, index)] = (r, c)
    result = {}
    for start, position in doors.items():
        distances = {position: 0}
        queue = deque([position])
        while queue:
            r, c = queue.popleft()
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < n and 0 <= nc < n and rows[nr][nc] == "." and (nr, nc) not in distances:
                    distances[nr, nc] = distances[r, c] + 1
                    queue.append((nr, nc))
        for target, endpoint in doors.items():
            if target != start and endpoint in distances:
                result[start, target] = distances[endpoint]
    return result


def expanded_graph(grid: str, previous: dict[str, Distances], width: int) -> Distances:
    """Compose children and retain exact distances between every outer-door pair."""
    rows = grid.splitlines()
    n = len(rows)
    adjacency = {}
    boundary = {}
    for r in range(n):
        for c in range(n):
            for (first, second), distance in previous[rows[r][c]].items():
                a, b = (r, c, *first), (r, c, *second)
                adjacency.setdefault(a, {})[b] = distance
                adjacency.setdefault(b, {})[a] = distance
            # Inter-room connections each cost one step (over the shared wall).
            if c + 1 < n:
                left = previous[rows[r][c]]
                right = previous[rows[r][c + 1]]
                east_ports = {port[1] for pair in left for port in pair if port[0] == EAST}
                west_ports = {port[1] for pair in right for port in pair if port[0] == WEST}
                for index in east_ports & west_ports:
                    a, b = (r, c, EAST, index), (r, c + 1, WEST, index)
                    adjacency.setdefault(a, {})[b] = 1
                    adjacency.setdefault(b, {})[a] = 1
            if r + 1 < n:
                top = previous[rows[r][c]]
                bottom = previous[rows[r + 1][c]]
                south_ports = {port[1] for pair in top for port in pair if port[0] == SOUTH}
                north_ports = {port[1] for pair in bottom for port in pair if port[0] == NORTH}
                for index in south_ports & north_ports:
                    a, b = (r, c, SOUTH, index), (r + 1, c, NORTH, index)
                    adjacency.setdefault(a, {})[b] = 1
                    adjacency.setdefault(b, {})[a] = 1
    for node in adjacency:
        r, c, side, index = node
        if side == WEST and c == 0 or side == EAST and c == n - 1:
            boundary[node] = (side, r * width + index)
        elif side == NORTH and r == 0 or side == SOUTH and r == n - 1:
            boundary[node] = (side, c * width + index)
    result = {}
    for start, label in boundary.items():
        distances = {start: 0}
        queue = [(0, start)]
        while queue:
            length, node = heapq.heappop(queue)
            if length != distances[node]:
                continue
            for neighbor, cost in adjacency[node].items():
                alt = length + cost
                if alt < distances.get(neighbor, INF):
                    distances[neighbor] = alt
                    heapq.heappush(queue, (alt, neighbor))
        for target, other in boundary.items():
            if target != start and target in distances:
                result[label, other] = distances[target]
    return result


def solve(text: str, expansions: int = 8) -> int:
    """Find minimum door-to-door steps after the specified recursive expansions."""
    if expansions < 0:
        raise ValueError("Expansion count must be nonnegative")
    rooms, side = parse(text)
    width = side
    graphs = {name: mundane_graph(mundane) for name, (_, mundane) in rooms.items()}
    for _ in range(expansions):
        graphs = {
            name: expanded_graph(recursive, graphs, width)
            for name, (recursive, _) in rooms.items()
        }
        width *= side
    root = expanded_graph(rooms["T"][0], graphs, width)
    crossing = [distance for (first, second), distance in root.items()
                if first[0] == WEST and second[0] == EAST]
    if not crossing:
        raise ValueError("No route from the left edge to the right edge")
    return min(crossing)


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
