"""
--- Day 1: Secret Entrance ---
https://adventofcode.com/2025/day/1
"""

# Given
NUM_OF_DIALS = 100
DIAL_START = 50

# Get the input
# Input are unique for each users
with open("day1/input.txt") as file:
    lines = file.read().splitlines()

# Solution
zeroes_total = 0
current_position = DIAL_START
dial_turns = lines

# Turn all dials while considering the circular nature of a dial
# Count the number of times a turn results to the dial placed at 0
for turn in dial_turns:
    direction = turn[0]
    distance = int(turn[1: ])

    if direction == "L":
        # Start at position 0 and 100+ clicks means it reached 0 at least once
        if current_position == 0 and distance >= 100:
            zeroes_count = (distance) // 100
            zeroes_total += zeroes_count
        # More clicks than current position means it reached 0 at least once
        elif current_position > 0 and current_position <= distance:
            zeroes_count = 1 + (distance - current_position) // 100
            zeroes_total += zeroes_count
        current_position = (current_position - distance) % 100

    else: # R
        # Diff means the number of clicked needed to reached 0 at least once
        diff = 100 - current_position
        if  diff <= distance:
            zeroes_count = 1 + (distance - diff) // 100
            zeroes_total += zeroes_count
        current_position = (current_position + distance) % 100

# Print the result
print(zeroes_total)

