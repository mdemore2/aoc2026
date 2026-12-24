"""Deduce locally forced PCB traces and sum their weighted printing costs."""

from collections import deque
import sys

# Bit positions are up, right, down, left.
SHAPES = {'|': 0b0101, '-': 0b1010, 'F': 0b0110,
          '7': 0b1100, 'L': 0b0011, 'J': 0b1001}
COSTS = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
STEPS = ((-1, 0), (0, 1), (1, 0), (0, -1))


def solve(text: str) -> int:
    """Return the cost of intact and uniquely deducible trace tiles."""
    rows = text.splitlines()
    if not rows:
        return 0
    width = len(rows[0])
    if not width or any(len(row) != width for row in rows):
        raise ValueError('board must be nonempty and rectangular')
    if any(tile not in '#.' + ''.join(SHAPES) for row in rows for tile in row):
        raise ValueError('unknown board tile')

    height = len(rows)
    domains = [set(SHAPES) if tile == '.' else ({tile} if tile != '#' else set())
               for row in rows for tile in row]
    queue = deque(i for i, domain in enumerate(domains) if domain)
    queued = set(queue)
    while queue:
        pos = queue.popleft()
        queued.remove(pos)
        y, x = divmod(pos, width)
        domain = domains[pos]
        for direction, (dy, dx) in enumerate(STEPS):
            ny, nx = y + dy, x + dx
            neighbor = ny * width + nx if 0 <= ny < height and 0 <= nx < width else None
            adjacent = domains[neighbor] if neighbor is not None else set()
            opposite = 1 << ((direction + 2) % 4)
            edge = 1 << direction
            allowed = {shape for shape in domain if any(bool(SHAPES[shape] & edge) ==
                                                        bool(SHAPES[other] & opposite)
                                                        for other in adjacent)} if adjacent else {
                shape for shape in domain if not SHAPES[shape] & edge}
            if allowed != domain:
                if not allowed:
                    raise ValueError('board has no consistent trace at a tile')
                domains[pos] = domain = allowed
                for sy, sx in STEPS:
                    ry, rx = y + sy, x + sx
                    if 0 <= ry < height and 0 <= rx < width:
                        other = ry * width + rx
                        if domains[other] and other not in queued:
                            queue.append(other)
                            queued.add(other)
    return sum(COSTS[next(iter(domains[y * width + x]))] * (1 + y + 1000 * x)
               for y, row in enumerate(rows) for x, _ in enumerate(row)
               if len(domains[y * width + x]) == 1)


if __name__ == '__main__':
    print(solve(sys.stdin.read()))
