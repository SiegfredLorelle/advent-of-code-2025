"""
--- Day 6: Trash Compactor ---
https://adventofcode.com/2025/day/6
"""


# Get the input
# Input are unique for each users
with open("day6/input.txt") as file:
    lines = file.read().splitlines()


# lines = [
#     "123 328  51 64 ",
#     " 45 64  387 23 ",
#     "  6 98  215 314",
#     "*   +   *   +  ",
# ]

# Solution
all_results = 0
rows = [line.split() for line in lines]

for col in range(len(rows[0])):
    operator = rows[len(rows) - 1][col]
    result = 0 if operator == "+" else 1

    for row in range(len(rows) - 1):
        if operator == "+":
            result += int(rows[row][col])
        else:
            result *= int(rows[row][col])
    print(result)
    all_results += result

print(all_results)
