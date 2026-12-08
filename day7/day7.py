import re
import sys
from fractions import Fraction
from pathlib import Path

Point = tuple[Fraction, Fraction]


def parse(text: str) -> list[tuple]:
    """Equations as ("at", X, (x, y)), ("from", Y, (dx, dy), X) or ("between", Z, X, Y)."""
    equations = []
    for line in text.strip().splitlines():
        if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
            equations.append(("at", m[1], (Fraction(m[2]), Fraction(m[3]))))
        elif m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
            equations.append(("from", m[1], (Fraction(m[2]), Fraction(m[3])), m[4]))
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
            equations.append(("between", m[1], m[2], m[3]))
        else:
            raise ValueError(f"bad line: {line}")
    return equations


def nodes_of(eq: tuple) -> list[str]:
    if eq[0] == "at":
        return [eq[1]]
    if eq[0] == "from":
        return [eq[1], eq[3]]
    return [eq[1], eq[2], eq[3]]


def component(equations: list[tuple], start: str) -> set[str]:
    """Connected component of start, where nodes sharing an equation are adjacent."""
    adj: dict[str, set[str]] = {}
    for eq in equations:
        ns = nodes_of(eq)
        for a in ns:
            adj.setdefault(a, set()).update(n for n in ns if n != a)
    seen = {start}
    stack = [start]
    while stack:
        for nb in adj.get(stack.pop(), ()):
            if nb not in seen:
                seen.add(nb)
                stack.append(nb)
    return seen


def solve_for(eq: tuple, node: str, sol: dict[str, Point]) -> Point:
    """Solve eq for node, given every other node in eq is solved."""
    if eq[0] == "at":
        return eq[2]
    if eq[0] == "from":
        _, y, (dx, dy), x = eq
        if node == y:
            return sol[x][0] + dx, sol[x][1] + dy
        return sol[y][0] - dx, sol[y][1] - dy
    _, z, x, y = eq
    if node == z:
        return (sol[x][0] + sol[y][0]) / 2, (sol[x][1] + sol[y][1]) / 2
    other = y if node == x else x
    return 2 * sol[z][0] - sol[other][0], 2 * sol[z][1] - sol[other][1]


def find(text: str, target: str = "SHOVEL") -> Point:
    equations = parse(text)
    comp = component(equations, target)
    by_node: dict[str, list[tuple]] = {n: [] for n in comp}
    for eq in equations:
        if eq[1] in comp:  # Filter out equations outside the component.
            for n in set(nodes_of(eq)):
                by_node[n].append(eq)

    sol: dict[str, Point] = {}
    while True:
        progress = False
        for node in comp:
            if node in sol:
                continue
            for eq in by_node[node]:
                if all(n in sol for n in nodes_of(eq) if n != node):
                    sol[node] = solve_for(eq, node, sol)
                    progress = True
                    if node == target:
                        return sol[node]
                    break
        if not progress:
            raise ValueError("stuck")


def fmt(p: Point) -> str:
    return ",".join(str(v) for v in p)


EXAMPLE = (
    "A is at 10606,13707\nB is +17,-161 from A\nC is -91,+60 from D\nE is at 10379,13888\n"
    "G is +0,-0 from H\nSHOVEL is between F and C\nF is at 9960,13817\nD is between E and B",
    "10185,13797",
)

if __name__ == "__main__":
    if "--examples" in sys.argv:
        text, expected = EXAMPLE
        print("Part 1", fmt(find(text)), "expected", expected)
    else:
        text = Path(__file__).with_name("input.txt").read_text()
        print("Part 1", fmt(find(text)))
