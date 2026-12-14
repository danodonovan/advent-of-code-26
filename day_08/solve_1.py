from pathlib import Path
import sys

input_file = Path(sys.argv[1])
_input = input_file.read_text().split("\n")

_, seed = _input[0].split(": ")
pstart = int(_input[1].split(": ")[1])
plen = int(_input[2].split(": ")[1])

print(f"Seed: {seed}\nPassword start: {pstart}\nPassword length: {plen}")

n_steps = 100
password = seed[:]
string_len = len(password)
for i in range(1, 100 + 1):
    print(f"iter {i}: string length {len(password)}")

    password += password[(i - 1):((i - 1) + i)][::-1]

    print(password)

    if pstart < len(password) and (pstart + plen) <= len(password):
        print(f"solution: {password[(pstart - 1):((pstart - 1) + plen)]}")
        break


