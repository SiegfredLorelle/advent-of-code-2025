"""
--- Day 11: Reactor ---
https://adventofcode.com/2025/day/11
"""


# Get the input
# Input are unique for each users
with open("day11/input.txt") as file:
    lines = file.read().splitlines()


# lines = [
#     "svr: aaa bbb",
#     "aaa: fft",
#     "fft: ccc",
#     "bbb: tty",
#     "tty: ccc",
#     "ccc: ddd eee",
#     "ddd: hub",
#     "hub: fff",
#     "eee: dac",
#     "dac: fff",
#     "fff: ggg hhh",
#     "ggg: out",
#     "hhh: out",
# ]


# Solution
from collections import defaultdict

devices_by_outputs = defaultdict(list)
for line in lines:
    device = line[ : 3].strip()
    outputs = line[5 : ].strip().split(" ")
    devices_by_outputs[device] = outputs

mem = {}
def dfs(device, must_visit):
    if device == "out":
        return 1 if not len(must_visit) else 0

    key = (device, tuple(sorted(must_visit)))
    if key in mem:
        return mem[key]

    tmp = must_visit.copy()
    if device in must_visit:
        tmp.remove(device)
    must_visit = tmp

    res = 0
    for output in devices_by_outputs[device]:
        res += dfs(output, must_visit)

    mem[key] = res
    return res



res = dfs("svr", {"dac", "fft"})
print(res)

