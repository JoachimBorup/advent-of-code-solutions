import functools
import sys

rows = [list(line.strip()) for line in sys.stdin]
manifold = {(r, c): ch for r, row in enumerate(rows) for c, ch in enumerate(row)}
start = (0, rows[0].index("S"))
split_beams = set()


@functools.lru_cache(maxsize=None)
def count_timelines(row: int, col: int) -> int:
    while (row, col) in manifold:
        if manifold[(row, col)] == "^":
            split_beams.add((row, col))
            return count_timelines(row, col - 1) + count_timelines(row, col + 1)
        row += 1
    return 1


timelines = count_timelines(*start)
print(f"Part 1: {len(split_beams)}")
print(f"Part 2: {timelines}")
