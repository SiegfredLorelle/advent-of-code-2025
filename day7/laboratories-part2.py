
"""
--- Day 7: Laboratories ---
https://adventofcode.com/2025/day/7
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
for idx, char in enumerate(lines[0]):
    if char == "S":
        start_col = idx
        break

height = len(lines)
width = len(lines[0])
mem = {}

def dfs(row, col):
    if (row, col) in mem:
        return mem[(row, col)]
    if row >= height:
        return 1
    if col < 0 or col >= width:
        return 0

    if lines[row][col] != "^":
        result = dfs(row + 1, col)
    else:
        left_possibilities = dfs(row + 1, col - 1)
        right_possibilities = dfs(row + 1, col + 1)
        result = left_possibilities + right_possibilities

    mem[(row, col)] = result
    return result

res = dfs(1, start_col)
print(res)

