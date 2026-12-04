import sys
from pathlib import Path


def has_instruction_set(barcode: str, i: int) -> bool:
    """True if some instruction set of length i reproduces the barcode."""
    constraints: list[list[str]] = [[] for _ in range(i)]
    for pos, color in enumerate(barcode):
        if color == "?":
            continue
        c = constraints[pos % i]
        if c and c[0] != color:
            return False  # Contradiction: exit early.
        if not c:
            c.append(color)
    return True


def min_instructions(barcode: str) -> int:
    for i in range(1, len(barcode) + 1):
        if has_instruction_set(barcode, i):
            return i
    return len(barcode)


def total_instructions(barcodes: list[str]) -> int:
    ans = 0
    for barcode in barcodes:
        ans += min_instructions(barcode)
    return ans


EXAMPLES = {"rgbrgbrgbr": 3, "?rv": 2, "o??v???y": 5, "??bg?v??": 4, "??b?????": 1, "???": 1}
EXAMPLE_2 = (
    "rro??\n?g\n?g???\n??r?????\n??g?\n??\nyy?v?o\n???v\nb?g??\n?y??v?or\n????r?o\n??\n?????\n?r??v?r",
    16,
)

if __name__ == "__main__":
    if "--examples" in sys.argv:
        print("Part 1")
        for barcode, expected in EXAMPLES.items():
            print(barcode, min_instructions(barcode), "expected", expected)
        print("Total", total_instructions(list(EXAMPLES)), "expected", 16)
        print("Part 2")
        text, expected = EXAMPLE_2
        print(min_instructions(text.replace("\n", "")), "expected", expected)
    else:
        text = Path(__file__).with_name("input.txt").read_text()
        print("Part 1", total_instructions(text.splitlines()))
        if "--part2" in sys.argv:
            print("Part 2", min_instructions(text.replace("\n", "")))
