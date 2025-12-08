import math
import sys
from collections import Counter

K = 1000  # 10 for sample, 1000 for full input

junction_boxes = [tuple(map(int, line.strip().split(","))) for line in sys.stdin]
pairs = sorted(
    (
        (sum((a - b) ** 2 for a, b in zip(box1, box2)), i, j)
        for i, box1 in enumerate(junction_boxes)
        for j, box2 in enumerate(junction_boxes[i + 1 :], start=i + 1)
    ),
    key=lambda pair: pair[0],
)

n = len(junction_boxes)
parent = list(range(n))
rank = [0] * n


def find(x: int) -> int:
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]


def union(a: int, b: int) -> bool:
    a, b = find(a), find(b)
    if a == b:
        return False
    if rank[a] < rank[b]:
        parent[a] = b
    elif rank[a] > rank[b]:
        parent[b] = a
    else:
        parent[b] = a
        rank[a] += 1
    return True


for _, i, j in pairs[:K]:
    union(i, j)

circuit_sizes = sorted(Counter(find(i) for i in range(n)).values())
last_i, last_j = None, None

for _, i, j in pairs[K:]:
    if union(i, j):
        last_i, last_j = i, j

print(f"Part 1: {math.prod(circuit_sizes[-3:])}")
print(f"Part 2: {junction_boxes[last_i][0] * junction_boxes[last_j][0]}")
