import operator
import sys
from functools import reduce
from itertools import pairwise

lines = [line.rstrip("\n") for line in sys.stdin.readlines()]
max_len = max(len(line) for line in lines)
lines = [line.ljust(max_len) for line in lines]
blank_columns = [
    col for col in range(max_len) if all(line[col] == " " for line in lines)
]

operations = {
    "+": lambda values: reduce(operator.add, values),
    "*": lambda values: reduce(operator.mul, values),
}

total = 0
real_total = 0

for start, end in list(pairwise([-1, *blank_columns, max_len])):
    *block, op = [line[start + 1 : end] for line in lines]
    numbers = list(map(int, block))
    real_numbers = [
        int("".join(n[i] for n in block if n[i])) for i in range(end - start - 1)
    ]

    total += operations[op.strip()](numbers)
    real_total += operations[op.strip()](real_numbers)

print(f"Part 1: {total}")
print(f"Part 2: {real_total}")
