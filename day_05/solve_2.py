from itertools import chain, product
from pathlib import Path
import re
import sys

input_file = Path(sys.argv[1])
input_data = input_file.read_text().strip()

print(f"Input data: {input_data}")

# ops
ops = dict(
    append=re.compile(r'\[(\d)\]'),
    multiply=re.compile(r'\[\*(\d)\]'),
    divide=re.compile(r'\[\/(\d)\]'),
    replace=re.compile(r'\[(\d)->(\d)\]'),
    oct=re.compile(r'\[(oct)\]'),
    bksp=re.compile(r'\[(bksp)\]')
)

numbers = {
    op_name: op.findall(input_data)
    for op_name, op in ops.items()
}

print(f"Numbers: {numbers}")
numbers_iter = [(name, value) for name, values in numbers.items() for value in values]

combinations = chain(
    map(lambda ni: (ni,), numbers_iter),
    product(numbers_iter, repeat=2),
    product(numbers_iter, repeat=3),
    product(numbers_iter, repeat=4),
    product(numbers_iter, repeat=5),
    product(numbers_iter, repeat=6),
    product(numbers_iter, repeat=7),
    product(numbers_iter, repeat=8),
)

len_combinations = [
    len(list(map(lambda ni: (ni,), numbers_iter))),
    len(list(product(numbers_iter, repeat=2))),
    len(list(product(numbers_iter, repeat=3))),
    len(list(product(numbers_iter, repeat=4))),
    len(list(product(numbers_iter, repeat=5))),
    len(list(product(numbers_iter, repeat=6))),
    len(list(product(numbers_iter, repeat=7))),
    len(list(product(numbers_iter, repeat=8))),
]



def calculate(value: str, button_op: str, button_value: str) -> str:
    if button_op == 'append':
        if value == '0':
            return str(button_value)
        return str(value) + str(button_value)
    elif button_op == 'multiply':
        return str(int(value) * int(button_value))
    elif button_op == 'divide':
        return str(int(value) // int(button_value))
    elif button_op == 'replace':
        old, new = button_value
        return str(value).replace(str(old), str(new))
    elif button_op == 'oct':
        return str(oct(int(value))[2:])
    elif button_op == 'bksp':
        v = str(value)[:-1]  # Remove last character
        return v if v != '' else '0'
    else:
        raise ValueError(f"Unknown operation: {button_op}")


value_sum = 0
value_sum_set = set()
for i, combo in enumerate(combinations):
    value_0 = '0'
    # print(f"Combination: {combo}")
    for button_op, button_value in combo:
        value_1 = calculate(value_0, button_op, button_value)
        # print(f'v0 {value_0} -> v1 {value_1}')
        if len(value_1) > 4:
            # continue
            break
        value_0 = value_1

    # print('v0', value_0)
    value_sum += int(value_0)

    value_sum_set.add(value_0)

    if i in len_combinations:
        print(f"Processed {i} combinations, {len(value_sum_set)}")


print(f"Value sum: {value_sum}")

value_sum = 0
for value in sorted(value_sum_set, key=lambda x: int(x)):
    # print(f"{value}")
    value_sum += int(value)
print(f"Value sum set: {value_sum}")
