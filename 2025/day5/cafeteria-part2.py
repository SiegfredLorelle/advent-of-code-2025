"""
--- Day 5: Cafeteria ---
https://adventofcode.com/2025/day/5
"""


# Get the input
# Input are unique for each users
with open("day5/input.txt") as file:
    lines = file.read().splitlines()


# Solution
ranges = []
for line in lines:
    if not line:
        break
    minimum, maximum = line.split("-")
    minimum, maximum = int(minimum), int(maximum)
    ranges.append((minimum, maximum))

# Sort ranges by start position
ranges.sort()

# Merge overlapping ranges
merged = []
for start, end in ranges:
    if merged and start <= merged[-1][1] + 1:
        # Overlapping or adjacent - merge with previous range
        merged[-1] = (merged[-1][0], max(merged[-1][1], end))
    else:
        # No overlap - add as new range
        merged.append((start, end))

# Count total IDs in merged ranges
total = 0
for start, end in merged:
    total += end - start + 1
print(total)
