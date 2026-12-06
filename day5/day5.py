import re
import sys
from pathlib import Path


def press(v: int, button: str) -> int:
    if button == "oct":
        return int(oct(v)[2:])
    if button == "bksp":
        return v // 10
    if button.startswith("*"):
        return v * int(button[1:])
    if button.startswith("/"):
        return v // int(button[1:])
    if "->" in button:
        a, b = button.split("->")
        return int(str(v).replace(a, b))
    return int(button) if v == 0 else int(str(v) + button)


def reachable_sum(buttons: list[str], max_depth: int = 3) -> int:
    queue: list[tuple[int, int]] = [(0, 0)]
    seen = {0}
    while queue:
        v, d = queue.pop(0)
        if d + 1 > max_depth:
            continue
        for button in buttons:
            nxt = press(v, button)
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, d + 1))
    return sum(seen)


def reachable_sum_unbounded(buttons: list[str]) -> int:
    queue: list[tuple[int, int]] = [(0, 0)]
    seen = {0}
    while queue:
        v, d = queue.pop(0)
        for button in buttons:
            nxt = press(v, button)
            if len(str(nxt)) > 4 or nxt in seen:
                continue
            seen.add(nxt)
            queue.append((nxt, d + 1))
    return sum(seen)


def parse(text: str) -> list[str]:
    return re.findall(r"\[([^\]]+)\]", text)


EXAMPLE = ("[9] [*9] [/2] [1->9] [oct] [bksp]", 4268)
EXAMPLE_2 = 35332647

if __name__ == "__main__":
    if "--examples" in sys.argv:
        text, expected = EXAMPLE
        print("Part 1", reachable_sum(parse(text)), "expected", expected)
        print("Part 2", reachable_sum_unbounded(parse(text)), "expected", EXAMPLE_2)
    else:
        buttons = parse(Path(__file__).with_name("input.txt").read_text())
        print("Part 1", reachable_sum(buttons))
        if "--part2" in sys.argv:
            print("Part 2", reachable_sum_unbounded(buttons))
