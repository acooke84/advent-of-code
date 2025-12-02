import re

def is_valid(id: int) -> bool:
    id_str = str(id)
    if len(id_str) % 2 == 1:
        return True

    mid = len(id_str) // 2
    return id_str[0:mid] != id_str[mid:]

def is_super_valid(id: int) -> bool:
    id_str = str(id)
    for i in range(1, (len(id_str) // 2) + 1):
        invalid = re.match(rf"({id_str[0:i]})+$", id_str[i:])
        if invalid:
            return False
    return True


def part1(input_file: str = "./inputs/day2.txt") -> str:
    sum = 0
    with open(input_file) as input:
        ranges = input.readline().split(',')
        for r in ranges:
            start, end = r.split('-')
            for id in range(int(start), int(end) + 1):
                sum += (id if not is_valid(id) else 0)

    return str(sum)

def part2(input_file: str = "./inputs/day2.txt") -> str:
    sum = 0
    with open(input_file) as input:
        ranges = input.readline().split(',')
        for r in ranges:
            start, end = r.split('-')
            for id in range(int(start), int(end) + 1):
                sum += (id if not is_super_valid(id) else 0)

    return str(sum)

print(part1())
print(part2())
