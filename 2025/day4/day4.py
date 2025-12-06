import sys

grid = [list(line) for line in sys.stdin.read().splitlines()]


def is_roll(row: int, col: int):
    return 0 <= row < len(grid) and 0 <= col < len(grid[row]) and grid[row][col] == "@"


def adjacent_rolls(row: int, col: int) -> int:
    ds = [-1, 0, 1]
    rolls = 0

    for drow in ds:
        for dcol in ds:
            if (drow != 0 or dcol != 0) and is_roll(row + drow, col + dcol):
                rolls += 1

    return rolls


def is_accessible_roll(row: int, col: int) -> bool:
    return is_roll(row, col) and adjacent_rolls(row, col) < 4


def accessible_rolls() -> set[tuple[int, int]]:
    rolls = set()

    for col in range(len(grid)):
        for row in range(len(grid[col])):
            if is_accessible_roll(col, row):
                rolls.add((col, row))

    return rolls


def simulate() -> int:
    rolls_removed = 0
    while True:
        rolls = accessible_rolls()
        if len(rolls) == 0:
            break

        rolls_removed += len(rolls)
        for col, row in rolls:
            grid[col][row] = "."

    return rolls_removed


print(f"Part 1: {len(accessible_rolls())}")
print(f"Part 2: {simulate()}")
