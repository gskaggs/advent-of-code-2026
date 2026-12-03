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

if __name__ == "__main__":
    if "--examples" in sys.argv:
        for text, expected in EXAMPLES:
            print(text.split("\n")[0], count_squares(text.split("\n")), "expected", expected)
    else:
        print(count_squares(Path(__file__).with_name("input.txt").read_text().splitlines()))
