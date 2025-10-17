def is_safe(report: list[int]) -> int:
    if report[0] > report[1]:
        report.reverse()
    for i in range(0, len(report) - 1):
        if report[i] >= report[i+1]:
            return 0
        if report[i+1] - report[i] > 3:
            return 0
    return 1

def is_super_safe(report: list[int]) -> int:
    return is_safe(report) or any(is_safe(report[0:i] + report[i+1:]) for i in range(len(report)))

def part1(input_file: str = "./inputs/day2.txt") -> str:
    with open(input_file) as input:
        return str(sum(is_safe([int(num.strip()) for num in line.split()]) for line in input.readlines()))
    
def part2(input_file: str = "./inputs/day2.txt") -> str:
    with open(input_file) as input:
        return str(sum(is_super_safe([int(num.strip()) for num in line.split()]) for line in input.readlines()))
    
print(part1())
print(part2())