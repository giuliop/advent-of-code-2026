import itertools
from typing import Callable

from dotenv import load_dotenv
from aocd import get_data

load_dotenv()
puzzle = get_data(day=5, year=2026)

type Button = Callable[[int], int]

def append(value: int) -> Button:
    return lambda screen: screen * 10 + value

def mul(value: int) -> Button:
    return lambda screen: screen * value

def div(value: int) -> Button:
    return lambda screen: screen // value

def replace(old: str, to: str) -> Button:
    return lambda screen: int(str(screen).replace(old, to))

def to_oct(screen: int) -> int:
    return int(oct(screen)[2:])

def bksp(screen: int) -> int:
    return screen // 10


def button_from(s: str) -> Button:
    s = s[1:-1]
    match s[0]:
        case "*":
            return mul(int(s[1]))
        case "/":
            return div(int(s[1]))
        case "o":
            return to_oct
        case "b":
            return bksp
        case _:
            if len(s) == 1:
                return append(int(s))
            else:
                return replace(s[0], s[-1])


def parse_input(input_text: str) -> list[Button]:
    return [button_from(s) for s in input_text.split()]


def part1(input_text: str) -> int:
    buttons = parse_input(input_text)
    results = set()
    for b1, b2, b3 in itertools.product(buttons, repeat=3):
        screen = 0
        results.add(b3(b2(b1(screen))))
    return sum(results)


print("Part 1 is", part1(puzzle))


def part2(input_text: str) -> int:
    buttons = parse_input(input_text)
    seen = {0}
    to_examine = [0]
    while to_examine:
        screen = to_examine.pop()
        for b in buttons:
            res = b(screen)
            if res <= 9999 and res not in seen:
                seen.add(res)
                to_examine.append(res)
    return sum(seen)


print("Part 2 is", part2(puzzle))


# TESTING

test_cases = [
    ("[9] [*9] [/2] [1->9] [oct] [bksp]", 4268),
]

for input_text, expected in test_cases:
    got = part1(input_text)
    assert got == expected, f"\n{input_text}\nExpected: {expected}, Got: {got}"

test_cases_part2 = [
    ("[9] [*9] [/2] [1->9] [oct] [bksp]", 35332647),
]

for input_text, expected in test_cases_part2:
    got = part2(input_text)
    assert got == expected, f"\n{input_text}\nExpected: {expected}, Got: {got}"
