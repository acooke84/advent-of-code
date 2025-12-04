MAX_BATTS_LEFT = 11

def find_max_joltage(batts: list[int], batts_left: int = MAX_BATTS_LEFT) -> int:
    if batts_left == 0:
        return max(batts)

    next_batt = 0
    next_batt_idx = 0
    for i, batt in enumerate(batts[:-batts_left]):
        if batt > next_batt:
            next_batt = batt
            next_batt_idx = i

    return pow(10, batts_left) * next_batt + find_max_joltage(batts[next_batt_idx+1:], batts_left - 1)

def part1(input_file: str = "./inputs/day3.txt") -> str:
    with open(input_file) as input:
        max_joltage = 0
        for bank in input:
            max_joltage += find_max_joltage([int(b) for b in bank.strip()], 1)
    return str(max_joltage)


def part2(input_file: str = "./inputs/day3.txt") -> str:
    with open(input_file) as input:
        max_joltage = 0
        for bank in input:
            max_joltage += find_max_joltage([int(b) for b in bank.strip()])
    return str(max_joltage)

print(part1())
print(part2())
