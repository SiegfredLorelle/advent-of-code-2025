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
def do_rectangles_overlap(rect1_min_x, rect1_min_y, rect1_max_x, rect1_max_y,
                          rect2_min_x, rect2_min_y, rect2_max_x, rect2_max_y):
    """
    Check if two axis-aligned rectangles overlap (share interior space).
    Returns False if they only touch at edges or corners.

    Uses strict inequality to distinguish between:
    - Touching (shares boundary) → False
    - Overlapping (shares interior) → True
    """
    overlaps_on_x_axis = rect1_min_x < rect2_max_x and rect1_max_x > rect2_min_x
    overlaps_on_y_axis = rect1_min_y < rect2_max_y and rect1_max_y > rect2_min_y

    return overlaps_on_x_axis and overlaps_on_y_axis


# Parse red tile coordinates
red_tiles = []
for line in tiles_coords:
    x, y = map(int, line.split(','))
    red_tiles.append((x, y))

# Build polygon edges
# Each edge connects two consecutive red tiles, forming the polygon boundary
# Green tiles lie on these edges and inside the polygon
polygon_edges = []
for i in range(len(red_tiles)):
    # Current red tile
    x1, y1 = red_tiles[i]
    # Next red tile (wraps around to close the polygon)
    x2, y2 = red_tiles[(i + 1) % len(red_tiles)]

    # Represent edge as a bounding box (rectangle)
    edge_min_x = min(x1, x2)
    edge_max_x = max(x1, x2)
    edge_min_y = min(y1, y2)
    edge_max_y = max(y1, y2)

    polygon_edges.append((edge_min_x, edge_min_y, edge_max_x, edge_max_y))

# Find the largest valid rectangle
max_area = 0

# Try all pairs of red tiles as opposite corners
for i in range(len(red_tiles)):
    for j in range(i + 1, len(red_tiles)):
        # Two red tiles that will be opposite corners
        corner1_x, corner1_y = red_tiles[i]
        corner2_x, corner2_y = red_tiles[j]

        # Calculate rectangle bounds
        rect_min_x = min(corner1_x, corner2_x)
        rect_max_x = max(corner1_x, corner2_x)
        rect_min_y = min(corner1_y, corner2_y)
        rect_max_y = max(corner1_y, corner2_y)

        # Check if this rectangle crosses any polygon edge
        # A rectangle is invalid if its interior overlaps with any edge
        # (Touching at corners is OK since corners are red tiles on the boundary)
        crosses_boundary = False

        for edge_min_x, edge_min_y, edge_max_x, edge_max_y in polygon_edges:
            if do_rectangles_overlap(rect_min_x, rect_min_y, rect_max_x, rect_max_y,
                                    edge_min_x, edge_min_y, edge_max_x, edge_max_y):
                crosses_boundary = True
                break

        # If rectangle doesn't cross the boundary, it's valid
        if not crosses_boundary:
            # Calculate area (add 1 because tiles are inclusive)
            width = abs(corner2_x - corner1_x) + 1
            height = abs(corner2_y - corner1_y) + 1
            area = width * height

            max_area = max(max_area, area)

print(max_area)
