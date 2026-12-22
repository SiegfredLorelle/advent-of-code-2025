"""
--- Day 11: Reactor ---
https://adventofcode.com/2025/day/11
"""


# Get the input
# Input are unique for each users
with open("day11/input.txt") as file:
    lines = file.read().splitlines()


# lines = [
#     "aaa: you hhh",
#     "you: bbb ccc",
#     "bbb: ddd eee",
#     "ccc: ddd eee fff",
#     "ddd: ggg",
#     "eee: out",
#     "fff: out",
#     "ggg: out",
#     "hhh: ccc fff iii",
#     "iii: out",
# ]


# Solution
from collections import defaultdict

devices_by_outputs = defaultdict(list)
for line in lines:
    device = line[ : 3].strip()
    outputs = line[5 : ].strip().split(" ")
    devices_by_outputs[device] = outputs

mem = {}
def dfs(device: str):
    if device == "out":
        return 1

    if device in mem:
        return mem[device]

    output_reached_count = 0
    for output in devices_by_outputs[device]:
        output_reached_count += dfs(output)

    mem[device] = output_reached_count
    return output_reached_count



res = dfs("you")
print(res)
