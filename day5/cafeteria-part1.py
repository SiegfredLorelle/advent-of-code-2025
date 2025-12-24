"""
--- Day 5: Cafeteria ---
https://adventofcode.com/2025/day/5
"""


# Get the input
# Input are unique for each users
with open("day5/input.txt") as file:
    lines = file.read().splitlines()


# Solution
ranges = set()
res = 0

for idx, line in enumerate(lines):
    if not line:
        break
    minimum, maximum = line.split("-")
    ranges.add((minimum, maximum))


split_idx = idx

for id in lines[split_idx + 1 : ]:
    for minimum, maximum in ranges:
        id = int(id)
        minimum = int(minimum)
        maximum = int(maximum)
        if minimum <= id and id <= maximum:
            res += 1
            break

print(res)
