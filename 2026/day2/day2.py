import sys
from collections import Counter


COLORS = "roygbv"


def part1(puzzle_input: str) -> int:
    positions = {color: index for index, color in enumerate(COLORS)}
    current = distance = 0

    for color in puzzle_input:
        next_position = positions[color]
        distance += (next_position - current - 1) % 6 + 1
        current = next_position

    return distance


def part2(puzzle_input: str) -> int:
    remaining = Counter(puzzle_input)
    current = distance = 0

    for _ in puzzle_input:
        for step in range(6, 0, -1):
            next_position = (current + step) % 6
            color = COLORS[next_position]
            if remaining[color]:
                remaining[color] -= 1
                distance += step
                current = next_position
                break

    return distance


def main() -> None:
    puzzle_input = sys.stdin.readline().strip()
    print(f"Part 1: {part1(puzzle_input)}")
    print(f"Part 2: {part2(puzzle_input)}")


if __name__ == "__main__":
    main()
