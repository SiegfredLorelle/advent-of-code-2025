
"""
https://--- Day 3: Foggy Forest ---
adventofcode.com/2026/day/3
"""

with open("2026/day3/input.txt") as file:
    lines = file.read().splitlines()

grid = lines

# test
# grid = [
#     "#...#",
#     ".....",
#     ".....",
#     ".....",
#     "#...#",
# ]
# 
# grid = [
#     ".#..#",
#     ".....",
#     ".....",
#     ".#..#",
#     ".....",
# ]
# 
# grid = [
#     ".....",
#     ".....",
#     ".##..",
#     ".##..",
#     ".....",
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
#     "#..#",
#     ".##.",
#     ".##.",
#     "#..#",
# ]
# 
# grid = [
#     "#...#",
#     ".....",
#     "..#.#",
#     ".....",
#     "#.#.#",
# ]
# 
# grid = [
#     "#...#..",
#     ".......",
#     "..#...#",
#     ".......",
#     "#...#..",
#     ".......",
#     "..#...#",
# ]
# 
# 
# grid = [
#     ".##..",
#     ".##.#",
#     ".....",
#     "#.##.",
#     "..##.",
# ]
# 
# grid = [
#     "#.#.#",
#     ".....",
#     "#.#.#",
#     ".....",
#     "#.#.#",
# ]
# 
# grid = [
#     "#####",
#     "#####",
#     "#####",
#     "#####",
#     "#####",
# ]

SIZE = len(grid)
squares_count = 0

for row_idx, row in enumerate(grid):
    for col_idx, cell in enumerate(row):

        if grid[row_idx][col_idx] != "#":
            continue

        for curr_size in range(1, SIZE - max(row_idx, col_idx)):
            if grid[row_idx + curr_size][col_idx] != "#":
                continue
            if grid[row_idx][col_idx + curr_size] != "#":
                continue
            if grid[row_idx + curr_size][col_idx + curr_size] != "#":
                continue

            squares_count += 1


print(squares_count)


