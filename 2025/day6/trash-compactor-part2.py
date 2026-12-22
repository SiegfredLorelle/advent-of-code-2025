"""
--- Day 6: Trash Compactor ---
https://adventofcode.com/2025/day/6
"""


# Get the input
# Input are unique for each users
with open("day6/input.txt") as file:
    lines = file.read().splitlines()


# Solution
# Find the maximum width
max_width = max(len(line) for line in lines)
# Pad all lines to the same width
padded_lines = [line.ljust(max_width) for line in lines]

all_results = 0
col = 0

while col < max_width:
    # Check if this is a separator column (all spaces)
    if all(padded_lines[row][col] == ' ' for row in range(len(padded_lines))):
        col += 1
        continue

    # Find the extent of this problem (until next separator or end)
    problem_end = col
    while problem_end < max_width:
        if all(padded_lines[row][problem_end] == ' ' for row in range(len(padded_lines))):
            break
        problem_end += 1

    # Get operator from last row
    operator = padded_lines[-1][col]

    # Extract numbers reading RIGHT-TO-LEFT through character positions
    numbers = []
    for char_pos in range(problem_end - 1, col - 1, -1):
        number_str = ""
        for row in range(len(padded_lines) - 1):  # Exclude operator row
            char = padded_lines[row][char_pos]
            if char != ' ':
                number_str += char
        if number_str:
            numbers.append(int(number_str))

    # Calculate result
    result = 0 if operator == "+" else 1
    for num in numbers:
        if operator == "+":
            result += num
        else:
            result *= num

    all_results += result
    col = problem_end

print(all_results)

