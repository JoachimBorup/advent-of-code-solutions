import sys

id_ranges, ids = sys.stdin.read().split("\n\n")
id_ranges = sorted(list(map(int, line.split("-"))) for line in id_ranges.splitlines())
ids = list(map(int, ids.splitlines()))

merged_id_ranges = [id_ranges[0]]
for start, end in id_ranges[1:]:
    last_start, last_end = merged_id_ranges[-1]
    if start > last_end + 1:
        merged_id_ranges.append([start, end])
    else:
        merged_id_ranges[-1][1] = max(last_end, end)

fresh_ingredient_ids = sum(
    any(start <= id_value <= end for start, end in id_ranges) for id_value in ids
)
total_fresh_ids = sum(end - start + 1 for start, end in merged_id_ranges)

print(f"Part 1: {fresh_ingredient_ids}")
print(f"Part 2: {total_fresh_ids}")
