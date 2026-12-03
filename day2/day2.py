import sys
from pathlib import Path

COLORS = "roygbv"


def distance(program: str) -> int:
    n = 0  # Times we've crossed from one roygbv block to the next.
    c = "r"  # Current cursor color.
    for color in program:
        if COLORS.index(color) <= COLORS.index(c):
            n += 1
        c = color
    return 6 * n + COLORS.index(c)


def step(cur: str, color: str) -> int:
    """Distance from cur to the next waypoint of color (same color is 6)."""
    return (COLORS.index(color) - COLORS.index(cur) - 1) % 6 + 1


def greedy_distance(program: str) -> int:
    remaining: dict[str, int] = {}
    for color in program:
        remaining[color] = remaining.get(color, 0) + 1

    ans = 0
    cur = "r"
    while any(count > 0 for count in remaining.values()):
        best = max((color for color, count in remaining.items() if count > 0), key=lambda color: step(cur, color))
        remaining[best] -= 1
        ans += step(cur, best)
        cur = best
    return ans


EXAMPLES = {"obbvb": 16, "roygbv": 11, "vbgyor": 30, "vvvvvv": 35}
EXAMPLES_2 = {"rybryb": 32, "vrvbvg": 33, "groovyyoyo": 55, "roygbvroygbvroygbv": 103}

if __name__ == "__main__":
    if "--examples" in sys.argv:
        print("Part 1")
        for program, expected in EXAMPLES.items():
            print(program, distance(program), "expected", expected)
        print("Part 2")
        for program, expected in EXAMPLES_2.items():
            print(program, greedy_distance(program), "expected", expected)
    else:
        program = Path(__file__).with_name("input.txt").read_text().strip()
        print("Part 1", distance(program))
        if "--part2" in sys.argv:
            print("Part 2", greedy_distance(program))
