
"""
--- Day 2: Fulminating Farmland ---
https://adventofcode.com/2026/day/2
"""

with open("2026/day2/input.txt") as file:
    lines = file.read()

instructions = list(lines.strip())
# tests
# instructions = "rybryb"
# instructions = "vrvbvg"
# instructions = "groovyyoyo"
# instructions = "roygbvroygbvroygbv"

waypoint_to_count = {
        "r": 0,
        "o": 0,
        "y": 0,
        "g": 0,
        "b": 0,
        "v": 0,
}



for instruction in instructions:
    waypoint_to_count[instruction] += 1



waypoint_order = "rvbgyo"
reordered_instructions = ""
for waypoint in waypoint_order:
    while waypoint_to_count[waypoint]:
        waypoint_to_count[waypoint] -= 1
        reordered_instructions += waypoint



total_distance = 0
curr_waypoint = 0
waypoint_to_num = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
}
WAYPOINT_COUNT = len(waypoint_to_num.keys())

for instruction in reordered_instructions:
    target_waypoint = waypoint_to_num[instruction]

    if target_waypoint > curr_waypoint:
        total_distance += target_waypoint - curr_waypoint

    else:
        total_distance += WAYPOINT_COUNT - curr_waypoint + target_waypoint
        curr_distance = target_waypoint

    curr_waypoint = target_waypoint



print(total_distance)




