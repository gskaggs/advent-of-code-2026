import math
import sys
from pathlib import Path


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


def build_grid(adj: dict[int, list[int]]) -> list[list[int]]:
    n = math.isqrt(len(adj))
    grid = [[-1] * n for _ in range(n)]
    used = {node: False for node in adj}

    def place(i: int, j: int, node: int) -> None:
        grid[i][j] = node
        used[node] = True

    # Step 2: arbitrary top-left corner and arbitrary neighbor to its right.
    corners = [node for node, neighbors in adj.items() if len(neighbors) == 2]
    place(0, 0, corners[0])
    place(0, 1, adj[corners[0]][0])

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


EXAMPLE = ("7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3", 6)

if __name__ == "__main__":
    if "--examples" in sys.argv:
        text, expected = EXAMPLE
        for row in build_grid(build_adj(text)):
            print(row)
        print("Part 1", middle(text), "expected", expected)
    else:
        print("Part 1", middle(Path(__file__).with_name("input.txt").read_text()))
