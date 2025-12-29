"""
--- Day 9: Movie Theater ---
https://adventofcode.com/2025/day/9
"""


# Get the input
# Input are unique for each users
with open("day9/input.txt") as file:
    lines = file.read().splitlines()
    tiles_coords = lines

# tiles_coords = [
#     "7,1",
#     "11,1",
#     "11,7",
#     "9,7",
#     "9,5",
#     "2,5",
#     "2,3",
#     "7,3",
# ]

# Solution
# Get the size of the rectangle for all possible pair of red tiles
res = 0
for idx, tile_coord1 in enumerate(tiles_coords):
    for tile_coord2 in tiles_coords[idx + 1 : ]:
        x1, y1 = tile_coord1.split(",")
        x1, y1 = int(x1), int(y1)
        x2, y2 = tile_coord2.split(",")
        x2, y2 = int(x2), int(y2)

        rectangle_size = (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)
        if res < rectangle_size:
            res = rectangle_size

print(res)
