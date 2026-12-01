import re
from pathlib import Path

numbers = [int(n) for n in re.findall(r"-?\d+", Path(__file__).with_name("input.txt").read_text())]

counts: dict[int, int] = {}
for number in numbers:
    counts[number] = counts.get(number, 0) + 1

# Three most common numbers, most common first.
top: list[int] = []
for number in counts:
    for i in range(3):
        if i == len(top) or counts[number] > counts[top[i]]:
            top.insert(i, number)
            del top[3:]
            break

print("Part 1")
for number in top:
    print(number, counts[number])

product = 1
for number in top:
    product *= number
print(product)

# Part 2: three least common numbers, least common first.
bottom: list[int] = []
for number in counts:
    for i in range(3):
        if i == len(bottom) or counts[number] < counts[bottom[i]]:
            bottom.insert(i, number)
            del bottom[3:]
            break

print("Part 2")
for number in bottom:
    print(number, counts[number])

product = 1
for number in bottom:
    product *= number
print(product)
