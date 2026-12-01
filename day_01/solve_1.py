import sys
from pathlib import Path

input_file = Path(sys.argv[1])


with input_file.open("r") as file:
    data = list(map(int, file.read().strip().splitlines()))

from collections import Counter

data_counter = Counter(data)

# most common
product = 1
for number, count in data_counter.most_common(3):
    print(f"Number: {number}, Count: {count}")
    product *= number

print(f"Product of the three most common numbers: {product}")

# least common
product = 1
for number, count in data_counter.most_common()[-3:]:
    print(f"Number: {number}, Count: {count}")
    product *= number

print(f"Product of the three leasmostt common numbers: {product}")
