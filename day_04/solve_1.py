from itertools import product, repeat
from pathlib import Path
import sys

input_file = Path(sys.argv[1])
input = input_file.read_text().splitlines()

colours = list("roygbv")


def replace_str_index(text, index=0, replacement=""):
    return f"{text[:index]}{replacement}{text[index + 1:]}"


def generate_repeat_candidate(barcode, n_instructions):
    repeat_candidate = barcode[:n_instructions + 1]

    wildcard_indices = [ix for ix, char in enumerate(repeat_candidate) if char == "?"]

    if not wildcard_indices:
        yield repeat_candidate

    for ccs in product(colours, repeat=len(wildcard_indices)):
        ccs = iter(ccs)
        yield "".join([
            next(ccs) if ix in wildcard_indices else char
            for ix, char in enumerate(repeat_candidate)
        ])


def min_instructions(barcode):
    max_instructions = len(barcode)
    for n_instructions in range(max_instructions):
        # print(f"n_instructions: {n_instructions}")
        for repeat_instructions in generate_repeat_candidate(barcode, n_instructions):
            instructions = "".join(list(repeat(repeat_instructions, max_instructions)))[:max_instructions]
            # print(f"repeat_instructions: {repeat_instructions} instructions: {instructions}")
            if is_match(barcode, candidate=instructions):
                print(f"Winner: {repeat_instructions}")
                return repeat_instructions

    raise Exception(f"Solution not found for {barcode}")


def is_match(barcode, candidate):
    # print(f'is_match {barcode} == {candidate}')

    if "?" in candidate:
        raise Exception(f"bad candidate: {candidate}")
    for b, c in zip(barcode, candidate):
        if b == "?":
            continue
        elif b != c:
            return False
    else:
        return True


accumulate = 0
for barcode in input:
    print(f"barcode: {barcode}")
    winner = min_instructions(barcode)
    accumulate += len(winner)

print(f"Total: {accumulate}")

