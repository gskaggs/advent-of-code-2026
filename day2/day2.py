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


EXAMPLES = {"obbvb": 16, "roygbv": 11, "vbgyor": 30, "vvvvvv": 35}

if __name__ == "__main__":
    if "--examples" in sys.argv:
        for program, expected in EXAMPLES.items():
            print(program, distance(program), "expected", expected)
    else:
        print(distance(Path(__file__).with_name("input.txt").read_text().strip()))
