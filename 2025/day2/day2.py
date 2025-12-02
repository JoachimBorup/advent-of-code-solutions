ranges = [tuple(map(int, r.split("-"))) for r in input().split(",")]
sum_repeat_2 = 0
sum_repeat_n = 0

for r in ranges:
    for i in range(r[0], r[1] + 1):
        value = str(i)
        if value[: len(value) // 2] == value[len(value) // 2 :]:
            sum_repeat_2 += i
        if value in (value + value)[1:-1]:
            sum_repeat_n += i

print(f"Part 1: {sum_repeat_2}")
print(f"Part 2: {sum_repeat_n}")
