import sys

groups = sys.stdin.read().strip().split('\n\n')
locks, keys = [], []

for group in groups:
    g = group.split('\n')
    
    heights = [0] * len(g[0])
    for y in range(len(g)):
        for x in range(len(g[y])):
            if g[y][x] == group[0]:
                heights[x] += 1

    (locks if group[0] == '#' else keys).append(heights)

print(f'Part 1: {sum(all(lock[i] <= key[i] for i in range(len(lock))) for lock in locks for key in keys)}')
