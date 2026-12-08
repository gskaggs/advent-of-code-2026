import math
import sys
from pathlib import Path
from typing import Optional


def build_adj(text: str) -> dict[int, list[int]]:
    """Step 1: bidirectional adjacency list."""
    adj: dict[int, list[int]] = {}
    for line in text.strip().splitlines():
        node, rest = line.split("-")
        a = int(node)
        for other in rest.split(","):
            b = int(other)
            adj.setdefault(a, [])
            adj.setdefault(b, [])
            if b not in adj[a]:
                adj[a].append(b)
            if a not in adj[b]:
                adj[b].append(a)
    return adj


def corners(adj: dict[int, list[int]]) -> list[int]:
    return [node for node, neighbors in adj.items() if len(neighbors) == 2]


def build_grid(adj: dict[int, list[int]], corner: Optional[int] = None, right: Optional[int] = None) -> list[list[int]]:
    n = math.isqrt(len(adj))
    grid = [[-1] * n for _ in range(n)]
    used = {node: False for node in adj}

    def place(i: int, j: int, node: int) -> None:
        grid[i][j] = node
        used[node] = True

    # Step 2: top-left corner and its neighbor to the right (arbitrary unless given).
    if corner is None:
        corner = corners(adj)[0]
    if right is None:
        right = adj[corner][0]
    place(0, 0, corner)
    place(0, 1, right)

    def next_border(prev: int) -> int:
        """Unused neighbor of prev that is on the border (an edge or a corner)."""
        return next(nb for nb in adj[prev] if len(adj[nb]) <= 3 and not used[nb])

    # Step 3: fill the rest.
    for i in range(n):
        for j in range(n):
            if grid[i][j] != -1:
                continue
            if i == 0:
                place(i, j, next_border(grid[0][j - 1]))
            elif j == 0:
                place(i, j, next_border(grid[i - 1][0]))
            else:
                common = set(adj[grid[i - 1][j]]) & set(adj[grid[i][j - 1]])
                place(i, j, next(nb for nb in common if not used[nb]))
    return grid


def middle(text: str) -> int:
    grid = build_grid(build_adj(text))
    n = len(grid)
    return grid[n // 2][n // 2]


def find(grid: list[list[int]], node: int) -> tuple[int, int]:
    for i, row in enumerate(grid):
        for j, value in enumerate(row):
            if value == node:
                return i, j
    raise ValueError(f"{node} not in grid")


def locate(text: str, targets: dict[int, tuple[int, int]], node: int) -> tuple[int, int]:
    """Try every (corner, right neighbor) layout; use the one matching targets via (x, y) = (j, i) + offset."""
    adj = build_adj(text)
    for corner in corners(adj):
        for right in adj[corner]:
            grid = build_grid(adj, corner, right)
            offsets = set()
            for light, (x, y) in targets.items():
                i, j = find(grid, light)
                offsets.add((x - j, y - i))
            if len(offsets) == 1:
                ox, oy = offsets.pop()
                i, j = find(grid, node)
                return j + ox, i + oy
    raise ValueError("no layout matches")


EXAMPLE = ("7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3", 6)
EXAMPLE_2 = ({1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7, (12, 22))
TARGETS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

if __name__ == "__main__":
    if "--examples" in sys.argv:
        text, expected = EXAMPLE
        for row in build_grid(build_adj(text)):
            print(row)
        print("Part 1", middle(text), "expected", expected)
        targets, node, expected_2 = EXAMPLE_2
        print("Part 2", locate(text, targets, node), "expected", expected_2)
    else:
        text = Path(__file__).with_name("input.txt").read_text()
        print("Part 1", middle(text))
        if "--part2" in sys.argv:
            print("Part 2", locate(text, TARGETS, 2026))
