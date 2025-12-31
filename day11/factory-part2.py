"""
--- Day 10: Factory ---
https://adventofcode.com/2025/day/10
"""

from functools import cache
from itertools import combinations, product

def parse_line(line):
    """
    Parse input line.

    Example input:
    [.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}

    Returns:
        buttons: list of sets, e.g. [{3}, {1,3}, {2}, {2,3}, {0,2}, {0,1}]
        targets: list of ints, e.g. [3, 5, 4, 7]
    """
    parts = line.split()

    # Parse buttons (everything in parentheses)
    buttons = []
    for part in parts[1:]:  # Skip the [light diagram]
        if part.startswith('('):
            # "(1,3)" -> {1, 3}
            button = set(map(int, part[1:-1].split(',')))
            buttons.append(button)

    # Parse targets (the thing in curly braces)
    # "{3,5,4,7}" -> [3, 5, 4, 7]
    targets = list(map(int, parts[-1][1:-1].split(',')))

    return buttons, targets


def solve_machine(buttons, targets):
    """
    Solve for minimum button presses using the recursive parity approach.

    Algorithm:
    1. Precompute all button combinations grouped by parity
    2. Recursively try patterns that match current goal's parity
    3. For each pattern: press buttons, halve remainder, recurse
    4. Return minimum across all patterns
    """
    num_counters = len(targets)
    num_buttons = len(buttons)

    # Convert buttons to coefficient tuples
    # Example: button {0, 2} with 4 counters -> (1, 0, 1, 0)
    coeffs = []
    for button in buttons:
        coeff = tuple(1 if i in button else 0 for i in range(num_counters))
        coeffs.append(coeff)

    # Precompute all patterns grouped by parity
    # patterns[parity] = {counter_changes: cost}
    patterns = {}
    for parity in product([0, 1], repeat=num_counters):
        patterns[parity] = {}

    # Try all 2^num_buttons combinations
    for num_pressed in range(num_buttons + 1):
        for button_combo in combinations(range(num_buttons), num_pressed):
            # Calculate counter changes for this combination
            changes = [0] * num_counters
            for button_idx in button_combo:
                for counter_idx in range(num_counters):
                    changes[counter_idx] += coeffs[button_idx][counter_idx]

            changes = tuple(changes)
            parity = tuple(c % 2 for c in changes)

            # Store first occurrence (minimum buttons for this pattern)
            if changes not in patterns[parity]:
                patterns[parity][changes] = num_pressed

    # Recursive solver with memoization
    @cache
    def solve(goal):
        """
        Minimum presses to reach goal.

        Base case: goal = (0, 0, ..., 0) -> 0 presses
        Recursive: try all patterns matching goal's parity
        """
        # Base case
        if all(v == 0 for v in goal):
            return 0

        # Get goal's parity
        goal_parity = tuple(v % 2 for v in goal)

        # Try all patterns matching this parity
        min_cost = float('inf')

        for pattern, pattern_cost in patterns[goal_parity].items():
            # Check if pattern doesn't overshoot
            if all(pattern[i] <= goal[i] for i in range(num_counters)):
                # Calculate new goal (halved remainder)
                new_goal = tuple((goal[i] - pattern[i]) // 2 
                                for i in range(num_counters))

                # Cost = pattern_cost + 2 * recursive_cost
                cost = pattern_cost + 2 * solve(new_goal)
                min_cost = min(min_cost, cost)

        return min_cost

    return solve(tuple(targets))



if __name__ == "__main__":
    # Read input
    with open("day10/input.txt") as file:
        lines = file.read().splitlines()

    total_presses = 0

    for line_num, line in enumerate(lines, 1):
        # Parse the line
        buttons, targets = parse_line(line)
        # Solve this machine

        presses = solve_machine(buttons, targets)
        total_presses += presses

    print(total_presses)

