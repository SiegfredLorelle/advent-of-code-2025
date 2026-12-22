
"""
--- Day 1: Dusty Shed ---
https://adventofcode.com/2026/day/1
"""

with open("2026/day1/input.txt") as file:
    lines = file.read().splitlines()

# # Sample test
# ids = [
# "57",
# "57",
# "55",
# "57",
# "76",
# "78",
# "57",
# "45",
# "43",
# "78",
# "43",
# "76",
# "43",
# "78",
# "57",
# "45",
# "57",
# "76",
# "43",
# "43",
# "76",
# ]

ids = lines
ids_count = {}

for id in ids:
        id = int(id)
        if id not in ids_count:
            ids_count[id] = 1
        else:
            ids_count[id] += 1


sorted_ids = sorted(
    ids_count.items(), 
    key=lambda item: item[1], 
    reverse=False,
)

least_common_product = sorted_ids[0][0] * sorted_ids[1][0] * sorted_ids[2][0]

print(least_common_product)
