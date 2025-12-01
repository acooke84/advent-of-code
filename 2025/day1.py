from collections import defaultdict

def part1(input_file: str = "./inputs/day1.txt") -> str:
    dial = 50
    passcode = 0
    with open(input_file) as input:
        for line in input.readlines():
            dir = line[0]
            val = int(line[1:]) * (-1 if dir == 'L' else 1)
            dial = (dial + val) % 100
            if dial == 0:
                passcode += 1
    return str(passcode)


def part2(input_file: str = "./inputs/day1.txt") -> str:
    dial = 50
    passcode = 0
    with open(input_file) as input:
        for line in input.readlines():
            dir = -1 if line[0] == 'L' else 1
            val = int(line[1:])
            for _ in range(abs(val)):
                dial = (dial + dir) % 100
                if dial == 0:
                    passcode += 1
    return str(passcode)


print(part1())
print(part2())
