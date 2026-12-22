"""
--- Day 10: Factory ---
https://adventofcode.com/2025/day/10
"""


# Get the input
# Input are unique for each users
with open("day10/input.txt") as file:
    manual = file.read().splitlines()


# manual = [
#     "[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}",
#     "[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}",
#     "[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}",
# ]


# Solution
from collections import deque

def parse_machine(line):
    parts = line.split()
    light_str = parts[0][1:-1]
    target = {i for i, c in enumerate(light_str) if c == '#'}
    num_lights = len(light_str)

    buttons = []
    for part in parts[1:]:
        if part.startswith('('):
            button = set(map(int, part[1:-1].split(',')))
            buttons.append(button)

    return num_lights, target, buttons

def solve_bfs(num_lights, target, buttons):
    target_state = frozenset(target)
    start_state = frozenset()

    queue = deque([(start_state, 0)])
    visited = {start_state}

    while queue:
        state, presses = queue.popleft()

        for button in buttons:
            # XOR: toggle lights in button
            new_state = state ^ button

            if new_state == target_state:
                return presses + 1

            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, presses + 1))




total = 0
for machine in manual:
    num_lights, target, buttons = parse_machine(machine)
    presses = solve_bfs(num_lights, target, buttons)
    total += presses

print(total)

