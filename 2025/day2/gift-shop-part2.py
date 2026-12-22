"""
--- Day 2: Gift Shop ---
https://adventofcode.com/2025/day/2#part2
"""


# Get the input
# Input are unique for each users
with open("day2/input.txt") as file:
    lines = file.read().split()
given_ranges = lines[0].split(",")


# Solution
invalid_total = 0
# Loop through each range
for given_range in given_ranges:
    start_range, end_range = given_range.split("-")
    start = int(start_range)
    end = int(end_range)

    # Loop through each value in the range
    for current_num in range(start, end + 1):
        current_num_str = str(current_num)
        length = len(current_num_str)

        # Try splitting ID in n times
        for pattern_len in range(1, length):
            # If valid, go next; if invalid, get the num of reps
            if length % pattern_len != 0:
                continue
            num_repetitions = length // pattern_len

            # Get the pattern and check it it matches
            if num_repetitions >= 2:
                pattern = current_num_str[: pattern_len]
                if pattern * num_repetitions == current_num_str:
                    invalid_total += current_num
                    break

print(invalid_total)
