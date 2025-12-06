"""
--- Day 1: Secret Entrance ---
https://adventofcode.com/2025/day/1
"""

from pathlib import Path

# Given
LOWEST_DIAL = 0
HIGHEST_DIAL = 99
NUM_OF_DIALS = 100
DIAL_START = 50

# Get the input
# Input are unique for each users
script_dir = Path(__file__).parent
with open("day1/input.txt") as file:
    lines = file.read().splitlines()

# Solution
num_of_times_dial_at_0 = 0
current_dial_at = DIAL_START
dial_turns = lines

# Turn all dials while considering the circular nature of a dial
# Count the number of times a turn results to the dial placed at 0
for turn in dial_turns:
    # Add/subtrct based on direction of dial
    if turn[0] == "L":
        current_dial_at -= int(turn[1: ])
    elif turn[0] == "R":
        current_dial_at += int(turn[1: ])

    # Make sure values within the bounds of the dial
    while current_dial_at < LOWEST_DIAL:
        current_dial_at += NUM_OF_DIALS
    while current_dial_at > HIGHEST_DIAL:
        current_dial_at -= NUM_OF_DIALS

    # Update the count when landing at 0
    if current_dial_at == 0:
        num_of_times_dial_at_0 += 1

# Print the result
print( num_of_times_dial_at_0)
