import sys

rotations = [(line[0], int(line[1:-1])) for line in sys.stdin]
dial, zeroes_dialed, zeroes_clicked = 50, 0, 0
prev_direction = "R"

for direction, distance in rotations:
    if direction != prev_direction:
        prev_direction = direction
        dial = 100 - dial

    dial = (dial % 100) + distance

    if dial % 100 == 0:
        zeroes_dialed += 1
    zeroes_clicked += dial // 100

print(f"Part 1: {zeroes_dialed}")
print(f"Part 2: {zeroes_clicked}")
