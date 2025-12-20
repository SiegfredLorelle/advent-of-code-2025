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
    usable_batteries = 12

    selected_batteries = []
    current_battery = 0 
    while len(selected_batteries) < usable_batteries:
        batteries_needed = usable_batteries - len(selected_batteries)
        batteries_left = batteries_count - current_battery
        skip_count = batteries_left - batteries_needed

        best_in_range = max(bank[current_battery : current_battery + skip_count + 1])

        if bank[current_battery] == best_in_range:
            selected_batteries.append(bank[current_battery])

        current_battery += 1


    max_jolts = int("".join(selected_batteries))
    total_jolts += max_jolts

print(total_jolts)
