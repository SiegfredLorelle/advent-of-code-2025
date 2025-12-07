"""
--- Day 2: Gift Shop ---
https://adventofcode.com/2025/day/2
"""


# Get the input
# Input are unique for each users
with open("day2/input.txt") as file:
    lines = file.read().split()
given_ranges = lines[0].split(",")

# Solution
invalid_total = 0
for given_range in given_ranges:
    start_range, end_range = given_range.split("-")

    # Get all possible digits where a number can be shown twice (divisble by 2)
    current_digit = len(start_range)
    while current_digit <= len(end_range):
        # Skip when digits cannot show a number twice
        if current_digit % 2 != 0:
            current_digit += 1
            continue

        # Minimum start of a digit, 0
        start_num = "1" + ("0" * (int(current_digit) - 1))
        # Split the minimum digit into two
        half_split = start_num[: len(start_num) // 2]
        # Get the maximum for that digit
        end_split = "9" * int(len(half_split))

        # Loop through the minimum up to the maximum,
        for current_half in range(int(half_split), int(end_split) + 1):
            current_num = int(str(current_half) * 2)
            if current_num < int(start_range):
                current_num = int(start_range)
                continue
            if current_num > int(end_range):
                break

            # Count all split that can repeated
            invalid_total += current_num

        current_digit += 1


print(invalid_total)
