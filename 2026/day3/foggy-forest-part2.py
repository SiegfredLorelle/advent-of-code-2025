
"""
https://--- Day 3: Foggy Forest ---
adventofcode.com/2026/day/3
"""

with open("2026/day3/input.txt") as file:
    lines = file.read().splitlines()

grid = lines

# # test
# grid = [
#     "#...#",
#     ".....",
#     ".....",
#     ".....",
#     "#...#",
# ]
# 
# grid = [
#     ".#...",
#     "....#",
#     ".....",
#     "#....",
#     "...#.",
# ]
# 
# grid = [
#     "..#..",
#     ".....",
#     "#...#",
#     ".....",
#     "..#..",
# ]
# 
# grid = [
#     "....#..",
#     ".......",
#     "#......",
#     ".......",
#     "......#",
#     ".......",
#     "..#....",
# ]
# 
# grid = [
#     "#..#..#",
#     ".......",
#     ".......",
#     "#..#..#",
#     ".......",
#     ".......",
#     "#..#..#",
# ]
# 
# grid = [
#     "..#....",
#     "....#..",
#     ".#....#",
#     "...#...",
#     "#....#.",
#     "..#....",
#     "....#..",
# ]
# 
# grid = [
#     "#.###",
#     ".##.#",
#     "##.##",
#     ".#.#.",
#     ".##.#",
# ]
# 
# grid = [
#     "#######",
#     "#######",
#     "#######",
#     "#######",
#     "#######",
#     "#######",
#     "#######",
# ]


HEIGHT  = len(grid)
WIDTH = len(grid[0])
squares_count = 0

for row_idx, row in enumerate(grid):
    for col_idx, cell in enumerate(row):

        if grid[row_idx][col_idx] != "#":
            continue

        # try every possible side (delta_row down, delta_col right)
        for delta_row in range(col_idx + 1):
            for delta_col in range(1, WIDTH - col_idx):
                if row_idx + delta_row + delta_col >= HEIGHT:
                    break

                if grid[row_idx + delta_row][col_idx + delta_col] != "#":
                    continue
                if grid[row_idx + delta_col][col_idx - delta_row] != "#":
                    continue
                if grid[row_idx + delta_row + delta_col][col_idx + delta_col - delta_row] != "#":
                    continue

                squares_count += 1



print(squares_count)

