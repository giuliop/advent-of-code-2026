from dotenv import load_dotenv
from aocd import get_data

load_dotenv()
puzzle = get_data(day=4, year=2026)


def has_period(barcode: str, period: int) -> bool:
    """Take a barcode and a period and return whether the barcode is made of a pattern
       of period length"""
    for offset in range(period):
        expected = None
        for i in range(offset, len(barcode), period):
            current = barcode[i]
            if current == "?":
                continue
            if expected is None:
                expected = current
            elif current != expected:
                return False
    return True


def shortest_pattern_len(barcode: str) -> int:
    """Take a barcode and return the shortest pattern's length that prints it"""
    if barcode == "":
        raise ValueError("Empty barcode received")

    for pattern_len in range(1, len(barcode)):
        if has_period(barcode, pattern_len):
            return pattern_len

    return len(barcode)


def part1(input_text: str) -> int:
    """Return total length of required patterns"""
    return sum(shortest_pattern_len(barcode) for barcode in input_text.splitlines())


print("Part 1 is", part1(puzzle))


def part2(input_text: str) -> int:
    """Return total length of required pattern"""
    barcode = "".join(input_text.splitlines())
    return shortest_pattern_len(barcode)


print("Part 2 is", part2(puzzle))


# TESTING

# (barcodes, minimum total instructions)
test_cases = [
    ("rgbrgbrgbr", 3),
    ("rgb", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1),
    (
        "rgbrgbrgbr\n"
        "?rv\n"
        "o??v???y\n"
        "??bg?v??\n"
        "??b?????\n"
        "???",
        16,
    ),
]

for input_text, expected in test_cases:
    got = part1(input_text)
    assert got == expected, f"\n{input_text}\nExpected: {expected}, Got: {got}"

test_cases_part2 = [
    (
        "rro???g?g?????r???????g???yy?v?o???v\n"
        "b?g???y??v?or????r?o????????r??v?r",
        16,
    ),
]

for input_text, expected in test_cases_part2:
    got = part2(input_text)
    assert got == expected, f"\n{input_text}\nExpected: {expected}, Got: {got}"

