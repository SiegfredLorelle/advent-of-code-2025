"""
--- Day 12: Christmas Tree Farm ---
https://adventofcode.com/2025/day/12
"""


# Get the input
# Input are unique for each users
with open("day12/input.txt", "r") as file:
    lines = file.read().splitlines()

# lines = [
#     "0:",
#     "###",
#     "##.",
#     "##.",
#     "",
#     "1:",
#     "###",
#     "##.",
#     ".##",
#     "",
#     "2:",
#     ".##",
#     "###",
#     "##.",
#     "",
#     "3:",
#     "##.",
#     "###",
#     "##.",
#     "",
#     "4:",
#     "###",
#     "#..",
#     "###",
#     "",
#     "5:",
#     "###",
#     ".#.",
#     "###",
#     "",
#     "4x4: 0 0 0 0 2 0",
#     "12x5: 1 0 1 0 2 2",
#     "12x5: 1 0 1 0 3 2",
# ]


"""
Solve the puzzle using the 9x heuristic.

The heuristic: 9 * number_of_presents <= total_area
This checks if each present can fit in a 3x3 bounding box.
"""
valid_regions = 0

for line in lines:
    if 'x' in line and ':' in line:
        # This is a region specification
        dims_part, counts_part = line.split(':')
        width, height = map(int, dims_part.strip().split('x'))
        shape_counts = list(map(int, counts_part.strip().split()))

        total_area = width * height
        total_presents = sum(shape_counts)

        # Heuristic: each present needs at most a 3x3 = 9 cell bounding box
        if 9 * total_presents <= total_area:
            valid_regions += 1



res = valid_regions
print(res)
