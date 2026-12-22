"""
--- Day 4: Printing Department ---
https://adventofcode.com/2025/day/4
"""


# Get the input
# Input are unique for each users
with open("day4/input.txt") as file:
    lines = file.read().splitlines()


# Solution
grid = [list(row) for row in lines]
COL_SIZE = len(grid)
ROW_SIZE = len(grid[0])
res = 0



def countAdjacent(row, col):
    adjacent_count = 0

    # Check lower right
    if row - 1 >= 0 and col + 1 < COL_SIZE and grid[row - 1][col + 1] == "@":
        adjacent_count += 1
    # Check right
    if col + 1 < COL_SIZE and grid[row][col + 1] == "@":
        adjacent_count += 1
    # Check upper right
    if row + 1 < ROW_SIZE and col + 1 < COL_SIZE and grid[row + 1][col + 1] == "@":
        adjacent_count += 1
    # Check upper middle
    if row + 1 < ROW_SIZE and grid[row + 1][col] == "@":
        adjacent_count += 1
    # Check upper left
    if row + 1 < ROW_SIZE and col - 1 >= 0 and grid[row + 1][col - 1] == "@":
        adjacent_count += 1
    # Check left
    if col - 1 >= 0 and grid[row][col - 1] == "@":
        adjacent_count += 1
    # Check lower left
    if row - 1 >= 0 and col - 1 >= 0 and grid[row - 1][col - 1] == "@":
        adjacent_count += 1
    # Check bottom middle
    if row - 1 >= 0 and grid[row - 1][col] == "@":
        adjacent_count += 1

    return adjacent_count


def rounds():
    rolls_of_paper = []
    col = 0
    while col < COL_SIZE:
        row = 0
        while row < ROW_SIZE:
            if grid[row][col] == "@":
                adjacent_count = countAdjacent(row, col)
                if adjacent_count < 4:
                    rolls_of_paper.append((row, col))
            row += 1
        col += 1

    for row, col in rolls_of_paper:
        grid[row][col] = "x"
    return len(rolls_of_paper)


while True:
    rolls_of_paper_count = rounds()
    res += rolls_of_paper_count
    if not rolls_of_paper_count:
        break

print(res)
