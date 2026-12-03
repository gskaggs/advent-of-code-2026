import sys
from pathlib import Path


def is_valid_square(grid: list[str], r: int, c: int, s: int) -> bool:
    """True if trees sit at (r, c), (r, c+s), (r+s, c), (r+s, c+s)."""
    n = len(grid)
    if s < 1 or r + s >= n or c + s >= n:
        return False
    return grid[r][c] == grid[r][c + s] == grid[r + s][c] == grid[r + s][c + s] == "#"


def count_squares(grid: list[str]) -> int:
    n = len(grid)
    ans = 0
    for s in range(n):
        for r in range(n):
            for c in range(n):
                if is_valid_square(grid, r, c, s):
                    ans += 1
    return ans


def is_tree(grid: list[str], r: int, c: int) -> bool:
    n = len(grid)
    return 0 <= r < n and 0 <= c < n and grid[r][c] == "#"


def is_valid_rotated_square(grid: list[str], r: int, c: int, s: int, d: int) -> bool:
    """Corners walk D down and S-D right, then turn clockwise; D=0 is grid-aligned."""
    if s < 1:
        return False
    return (
        is_tree(grid, r, c)
        and is_tree(grid, r + d, c + s - d)
        and is_tree(grid, r + s, c + s - 2 * d)
        and is_tree(grid, r + s - d, c - d)
    )


def count_rotated_squares(grid: list[str]) -> int:
    n = len(grid)
    ans = 0
    for r in range(n):
        for c in range(n):
            if grid[r][c] != "#":
                continue
            for s in range(n):
                for d in range(s):
                    if is_valid_rotated_square(grid, r, c, s, d):
                        ans += 1
    return ans


EXAMPLES = [
    ("#...#\n.....\n.....\n.....\n#...#", 1),
    (".#..#\n.....\n.....\n.#..#\n.....", 1),
    (".....\n.....\n.##..\n.##..\n.....", 1),
    ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 1),
    ("#..#\n.##.\n.##.\n#..#", 2),
    ("#...#\n.....\n..#.#\n.....\n#.#.#", 2),
    ("#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#", 2),
    (".##..\n.##.#\n.....\n#.##.\n..##.", 2),
    ("#.#.#\n.....\n#.#.#\n.....\n#.#.#", 5),
    ("#####\n#####\n#####\n#####\n#####", 30),
]

EXAMPLES_2 = [
    ("#...#\n.....\n.....\n.....\n#...#", 1),
    (".#...\n....#\n.....\n#....\n...#.", 1),
    ("..#..\n.....\n#...#\n.....\n..#..", 1),
    ("....#..\n.......\n#......\n.......\n......#\n.......\n..#....", 1),
    ("#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#", 6),
    ("..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..", 6),
    ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 5),
    ("\n".join(["#######"] * 7), 196),
]

if __name__ == "__main__":
    if "--examples" in sys.argv:
        print("Part 1")
        for text, expected in EXAMPLES:
            print(text.split("\n")[0], count_squares(text.split("\n")), "expected", expected)
        print("Part 2")
        for text, expected in EXAMPLES_2:
            print(text.split("\n")[0], count_rotated_squares(text.split("\n")), "expected", expected)
    else:
        grid = Path(__file__).with_name("input.txt").read_text().splitlines()
        print("Part 1", count_squares(grid))
        if "--part2" in sys.argv:
            print("Part 2", count_rotated_squares(grid))
