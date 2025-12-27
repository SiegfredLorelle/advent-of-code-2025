"""
--- Day 6: Trash Compactor ---
https://adventofcode.com/2025/day/6
"""


# Get the input
# Input are unique for each users
with open("day7/input.txt") as file:
    lines = file.read().splitlines()


# lines = [
# ".......S.......",
# ".......|.......",
# "......|^|......",
# "......|.|......",
# ".....|^|^|.....",
# ".....|.|.|.....",
# "....|^|^|^|....",
# "....|.|.|.|....",
# "...|^|^|||^|...",
# "...|.|.|||.|...",
# "..|^|^|||^|^|..",
# "..|.|.|||.|.|..",
# ".|^|||^||.||^|.",
# ".|.|||.||.||.|.",
# "|^|^|^|^|^|||^|",
# "|.|.|.|.|.|||.|",
#         ]


# Solution
res = 0
curr_tacheons = set()
for idx, char in enumerate(lines[0]):
    if char == "S":
        curr_tacheons.add(idx)
        break

for line in lines[1 : ]:
    if "^" not in line:
        continue

    for idx, char in enumerate(line):
        if char == "^" and idx in curr_tacheons:
            res += 1
            curr_tacheons.remove(idx)
            curr_tacheons.add(idx - 1)
            curr_tacheons.add(idx + 1)

print(res)

