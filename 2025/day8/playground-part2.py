"""
--- Day 8: Playground ---
https://adventofcode.com/2025/day/8
"""

from collections import defaultdict

# Get the input
# Input are unique for each users
with open("day8/input.txt") as file:
    lines = file.read().splitlines()
    box_coords = lines


# Solution
# Calculate ALL distances between all possible box pairs
dist_box_coords_map = defaultdict(list)
for idx1 in range(len(box_coords)):
    for idx2 in range(idx1 + 1, len(box_coords)):
        box_coord1 = box_coords[idx1]
        box_coord2 = box_coords[idx2]
        x1, y1, z1 = box_coord1.split(",")
        x1, y1, z1 =  int(x1), int(y1), int(z1)
        x2, y2, z2 = box_coord2.split(",")
        x2, y2, z2 =  int(x2), int(y2), int(z2)

        dist =  abs( ( ((x2 - x1) ** 2) + ((y2 - y1) ** 2) + ((z2 - z1) ** 2) ) ** 0.5)
        dist_box_coords_map[dist].append((idx1, idx2))

# Sort the distances from shortest to longest
sorted_dists = sorted(dist_box_coords_map)


# Create a Union Find to connect the closest boxes
# Union Find
class UnionFind:
    def __init__(self, length):
        self.parent = list(range(length))
        self.rank = [0] * length

    def find(self, idx):
        if self.parent[idx] != idx:
            self.parent[idx] = self.find(self.parent[idx])
        return self.parent[idx]

    def union(self, idx1, idx2):
        root1 = self.find(idx1)
        root2 = self.find(idx2)

        if root1 == root2:
            return False

        if self.rank[root1] < self.rank[root2]:
            self.parent[root1] = root2
        elif self.rank[root1] > self.rank[root2]:
            self.parent[root2] = root1
        else:
            self.parent[root2] = root1
            self.rank[root1] += 1

        return True



# Connect all boxes in order from shortest distance to farthest
union_find = UnionFind(len(box_coords))
num_components = len(box_coords)
for dist in sorted_dists:
    for idx1, idx2 in dist_box_coords_map[dist]:
        if union_find.union(idx1, idx2):
            last_connection = idx1, idx2

            if num_components == 1:
                break

    if num_components == 1:
        break

# Multiply the X coordinates of the last two boxes connected for the result
idx1, idx2 = last_connection
x1 = int(box_coords[idx1].split(",")[0])
x2 = int(box_coords[idx2].split(",")[0])
res = x1 * x2
print(res)

