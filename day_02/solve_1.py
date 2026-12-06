from itertools import pairwise
from pathlib import Path
import sys

input_file = Path(sys.argv[1])

input = input_file.read_text().strip().splitlines()

pattern = "roygbv"


def distance(start, end):
    start_index = pattern.index(start)
    end_index = pattern.index(end)

    if start_index == end_index:
        value = len(pattern)
    elif start_index < end_index:
        value = pattern.index(end) - pattern.index(start)
    else:
        value = len(pattern) - pattern.index(start) + pattern.index(end)
    print(f"{start} -> {end}: {value}")
    return value


for program in input:
    print(f"pattern: {program}")

    # part 2: sort program
    program = "".join(sorted(program, key=lambda x: pattern.index(x) or len(pattern), reverse=True))

    print(f"sorted: {program}")

    d = 0
    for a, b in pairwise("r" + program):
        d += distance(a, b)
    print(f"result: {d}")

