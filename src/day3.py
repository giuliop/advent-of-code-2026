from collections import defaultdict
from itertools import combinations, product

from dotenv import load_dotenv
from aocd import get_data

load_dotenv()
puzzle = get_data(day=3, year=2026)

type World = defaultdict[int, set[int]]

def make_world(input: str) -> World:
    world = defaultdict(set)
    for i, row in enumerate(input.splitlines()):
        for j, char in enumerate(row):
            if char == '#':
                world[i].add(j)
    return world


def is_square(world: World, row1, col1, col2) -> bool:
    """Given two column indexes for a row index check if it
       form a square with another row below it"""
    length = abs(col1 - col2)
    row2 = row1 + length
    columns = world.get(row2, ())
    return col1 in columns and col2 in columns


def count_squares(world: World) -> int:
    res = 0
    for row, columns in world.items():
        for col1, col2 in combinations(columns, 2):
            if is_square(world, row, col1, col2):
                res += 1
    return res


print("Part 1 is", count_squares(make_world(puzzle)))

def is_rotated_square(world: World, row1, col1, row2, col2) -> bool:
    """Given two vertexes, check if they are the top edge
       of a rotated square"""
    vertical_length = row2 - row1

    if col2 < col1 and col1 - col2 == vertical_length:
        return False # avoid double counting diamonds

    horizontal_length = abs(col1 - col2)
    if vertical_length > horizontal_length:
        return False # not a top edge of a rotated square

    if col1 < col2:
        vertical_length = -vertical_length
    col3 = col1 + vertical_length
    col4 = col2 + vertical_length

    columns3 = world.get(row1 + horizontal_length, ())
    columns4 = world.get(row2 + horizontal_length, ())
    return  col3 in columns3 and col4 in columns4


def count_squares_part2(world: World) -> int:
    # the non-rotated squares
    res = count_squares(world)

    # the rotated squares
    last_row = next(reversed(world), -1)
    for row1, row2 in combinations(world, 2):
        if row2 - row1 > last_row - row2:
            continue # no space left for a square

        res += sum(
            is_rotated_square(world, row1, col1, row2, col2)
            for col1, col2 in product(world[row1], world[row2])
        )
    return res


print("Part 2 is", count_squares_part2(make_world(puzzle)))


# TESTING

# (forest map, expected square count)
test_cases = [
    (
        "#...#\n"
        ".....\n"
        ".....\n"
        ".....\n"
        "#...#",
        1,
    ),
    (
        ".#..#\n"
        ".....\n"
        ".....\n"
        ".#..#\n"
        ".....",
        1,
    ),
    (
        ".....\n"
        ".....\n"
        ".##..\n"
        ".##..\n"
        ".....",
        1,
    ),
    (
        "#.###\n"
        ".##.#\n"
        "##.##\n"
        ".#.#.\n"
        ".##.#",
        1,
    ),
    (
        "#..#\n"
        ".##.\n"
        ".##.\n"
        "#..#",
        2,
    ),
    (
        "#...#\n"
        ".....\n"
        "..#.#\n"
        ".....\n"
        "#.#.#",
        2,
    ),
    (
        "#...#..\n"
        ".......\n"
        "..#...#\n"
        ".......\n"
        "#...#..\n"
        ".......\n"
        "..#...#",
        2,
    ),
    (
        ".##..\n"
        ".##.#\n"
        ".....\n"
        "#.##.\n"
        "..##.",
        2,
    ),
    (
        "#.#.#\n"
        ".....\n"
        "#.#.#\n"
        ".....\n"
        "#.#.#",
        5,
    ),
    (
        "#####\n"
        "#####\n"
        "#####\n"
        "#####\n"
        "#####",
        30,
    ),
]

for input, expected in test_cases:
    got = count_squares(make_world(input))
    assert got == expected, f"\n{input}\nExpected: {expected}, Got: {got}"


# (forest map, expected square count including rotations)
test_cases_part2 = [
    (
        "#...#\n"
        ".....\n"
        ".....\n"
        ".....\n"
        "#...#",
        1,
    ),
    (
        ".#...\n"
        "....#\n"
        ".....\n"
        "#....\n"
        "...#.",
        1,
    ),
    (
        "..#..\n"
        ".....\n"
        "#...#\n"
        ".....\n"
        "..#..",
        1,
    ),
    (
        "....#..\n"
        ".......\n"
        "#......\n"
        ".......\n"
        "......#\n"
        ".......\n"
        "..#....",
        1,
    ),
    (
        "#..#..#\n"
        ".......\n"
        ".......\n"
        "#..#..#\n"
        ".......\n"
        ".......\n"
        "#..#..#",
        6,
    ),
    (
        "..#....\n"
        "....#..\n"
        ".#....#\n"
        "...#...\n"
        "#....#.\n"
        "..#....\n"
        "....#..",
        6,
    ),
    (
        "#.###\n"
        ".##.#\n"
        "##.##\n"
        ".#.#.\n"
        ".##.#",
        5,
    ),
    (
        "#######\n"
        "#######\n"
        "#######\n"
        "#######\n"
        "#######\n"
        "#######\n"
        "#######",
        196,
    ),
]

for input, expected in test_cases_part2:
    got = count_squares_part2(make_world(input))
    assert got == expected, f"\n{input}\nExpected: {expected}, Got: {got}"

