import sys


def part1(puzzle_input: str) -> int:
    grid = puzzle_input.split()
    if not grid:
        return 0

    rows = [int(row.replace(".", "0").replace("#", "1"), 2) for row in grid]
    height, width = len(rows), len(grid[0])
    squares = 0

    for size in range(1, min(height, width)):
        for top in range(height - size):
            shared_trees = rows[top] & rows[top + size]
            squares += (shared_trees & (shared_trees >> size)).bit_count()

    return squares


def part2(puzzle_input: str) -> int:
    trees = {
        (x, y)
        for y, row in enumerate(puzzle_input.split())
        for x, cell in enumerate(row)
        if cell == "#"
    }
    points = list(trees)
    diagonal_count = 0

    for index, (x1, y1) in enumerate(points):
        for x2, y2 in points[index + 1 :]:
            dx, dy = x2 - x1, y2 - y1
            if (dx - dy) % 2:
                continue

            x_sum, y_sum = x1 + x2, y1 + y2
            corner1 = ((x_sum - dy) // 2, (y_sum + dx) // 2)
            corner2 = ((x_sum + dy) // 2, (y_sum - dx) // 2)
            if corner1 in trees and corner2 in trees:
                diagonal_count += 1

    return diagonal_count // 2


def main() -> None:
    puzzle_input = sys.stdin.read()
    print(f"Part 1: {part1(puzzle_input)}")
    print(f"Part 2: {part2(puzzle_input)}")


if __name__ == "__main__":
    main()
