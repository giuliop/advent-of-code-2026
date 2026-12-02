from dotenv import load_dotenv
from aocd import get_data

load_dotenv()
puzzle = get_data(day=2, year=2026)

pattern = "roygbv"
length = len(pattern)

# maps current,destination -> steps
steps_between = {}
for start_pos, start in enumerate(pattern):
    for end_pos, end in enumerate(pattern):
        dist = end_pos - start_pos
        if dist <= 0:
            dist += length
        steps_between[start, end] = dist


def count_steps(program: str) -> int:
    """Count steps in program"""
    pos = "r"
    total_steps = 0
    for dest in program:
        total_steps += steps_between[pos, dest]
        pos = dest
    return total_steps


print("Part 1:", count_steps(puzzle))


def count_steps_part2(program: str) -> int:
    """Count max step if we can reorder program"""
    # A full lap from r traverses o, y, g, b, v, r
    # To maximize steps we arrange colors in reverse order
    # We make len(program) moves and all of those moves wrap around
    # except the first move from "r" to a different color.
    # These can be modelled as len(program)-1 laps plus a final offset
    # between 'r' and the closest color
    colors = set(program)
    laps_steps = length * (len(program) - 1)
    offset = min(steps_between["r", c] for c in colors)
    total_steps = laps_steps + offset
    return total_steps


print("Part 2:", count_steps_part2(puzzle))


# TESTING #

# (program, distance)
test_cases = [("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)]
for program, expected in test_cases:
    actual = count_steps(program)
    assert actual == expected, f"{program=}, {expected=}, {actual=}"

# (program, distance)
test_cases_part2 = [("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)]
for program, expected in test_cases_part2:
    actual = count_steps_part2(program)
    assert actual == expected, f"{program=}, {expected=}, {actual=}"
