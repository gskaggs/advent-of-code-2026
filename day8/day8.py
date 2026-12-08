import re
import sys
from pathlib import Path


def parse(text: str) -> tuple[str, int, int]:
    seed = re.search(r"Seed: (\w+)", text).group(1)
    start = int(re.search(r"Password start: (\d+)", text).group(1))
    length = int(re.search(r"Password length: (\d+)", text).group(1))
    return seed, start, length


def password(text: str) -> str:
    seed, start, length = parse(text)
    s = list(seed)
    end = start - 1 + length
    n = 1
    while len(s) < end:
        s.extend(reversed(s[n - 1 : 2 * n - 1]))
        n += 1
    return "".join(s[start - 1 : end])


EXAMPLE = ("Seed: abcde\nPassword start: 60\nPassword length: 8", "dceacbed")

if __name__ == "__main__":
    if "--examples" in sys.argv:
        text, expected = EXAMPLE
        print("Part 1", password(text), "expected", expected)
    else:
        text = Path(__file__).with_name("input.txt").read_text()
        print("Part 1", password(text))
