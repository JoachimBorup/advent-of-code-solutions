import sys
from collections import Counter
from math import prod


def part1(container_ids: list[int]) -> int:
    counts = Counter(container_ids)
    return prod(container_id for container_id, _ in counts.most_common(3))


def part2(container_ids: list[int]) -> int:
    counts = Counter(container_ids)
    return prod(container_id for container_id, _ in counts.most_common()[-3:])


def main() -> None:
    container_ids = [int(value) for value in sys.stdin.read().split()]
    print(f"Part 1: {part1(container_ids)}")
    print(f"Part 2: {part2(container_ids)}")


if __name__ == "__main__":
    main()
