"""
--- Day 3: Lobby ---
https://adventofcode.com/2025/day/3
"""


# Get the input
# Input are unique for each users
with open("day3/input.txt") as file:
    lines = file.read().split()
banks = lines


# Solution
total_jolts = 0
# Loop through each bank
for bank in banks:
    batteries_count = len(bank)

    # Pass each jolt of the battery once
    tens_index = 0
    ones_index = 1
    current_index = 1
    while True:
        # Base case indicating we we passed all batteries
        if current_index >= batteries_count:
            break
        # Update tens digits to get max jolts
        while (bank[current_index] > bank[tens_index] and
               current_index != batteries_count - 1):
            tens_index = current_index
            current_index += 1
            ones_index = current_index
        # Update ones digits to get max jolts
        if bank[current_index] > bank[ones_index]:
            ones_index = current_index

        current_index += 1

    # Add the max jolts for this bank
    max_jolts = int(str(bank[tens_index]) + str(bank[ones_index]))
    total_jolts += max_jolts

print(total_jolts)
