from dotenv import load_dotenv
from aocd import get_data
from collections import defaultdict
import math

load_dotenv()
puzzle = get_data(day=1, year=2026)

def sorted_ids(input: str) -> list[int]:
    """Sort ids by count in ascending order"""
    ids = [int(id) for id in input.split()]

    counted_ids = defaultdict(int)
    for k in ids:
        counted_ids[k] += 1

    return sorted(counted_ids.keys(), key=lambda k: counted_ids[k])

def part1(input: str) -> int:
    """Multiply the top three IDs by count"""
    return(math.prod(sorted_ids(input)[-3:]))

print("Part 1:", part1(puzzle))

def part2(input: str) -> int:
    """Multiply the bottom tree iDs by count"""
    return(math.prod(sorted_ids(input)[:3]))

print("Part 2:", part2(puzzle))

