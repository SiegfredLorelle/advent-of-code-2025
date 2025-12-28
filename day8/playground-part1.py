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
        self.size = [1] * length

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
            self.size[root2] += self.size[root1]
        elif self.rank[root1] > self.rank[root2]:
            self.parent[root2] = root1
            self.size[root1] += self.size[root2]
        else:
            self.parent[root2] = root1
            self.size[root1] += self.size[root2]
            self.rank[root1] += 1

        return True

    def get_component_sizes(self):
        component_sizes = {}
        for idx in range(len(self.parent)):
            root = self.find(idx)
            if root not in component_sizes:
                component_sizes[root] = self.size[root]
        return list(component_sizes.values())


# Connect the closest boxes to each other 1000 times
union_find = UnionFind(len(box_coords))
connections_made = 0
for dist in sorted_dists:
    if connections_made == 1000:
        break

    for idx1, idx2 in dist_box_coords_map[dist]:
        if connections_made == 1000:
            break
        union_find.union(idx1, idx2)
        connections_made += 1

# Get the top 3 largest group of box conections for the result
sizes = union_find.get_component_sizes()
sizes.sort(reverse=True)
res = sizes[0] * sizes[1] * sizes[2]
print(res)
