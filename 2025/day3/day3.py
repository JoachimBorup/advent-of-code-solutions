import sys

banks = [[int(battery) for battery in bank] for bank in sys.stdin.read().splitlines()]


def total_joltage(batteries: int) -> int:
    joltage = 0

    for bank in banks:
        start_index = 0

        for i in range(batteries):
            remaining_slots = batteries - i - 1
            best_battery = max(bank[start_index : len(bank) - remaining_slots])
            start_index = bank.index(best_battery, start_index) + 1
            joltage += best_battery * (10**remaining_slots)

    return joltage


print(f"Part 1: {total_joltage(2)}")
print(f"Part 2: {total_joltage(12)}")
