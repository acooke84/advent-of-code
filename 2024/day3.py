import re
import numpy as np

def part1(input_file: str = "./inputs/day3.txt") -> str:
    with open(input_file) as input:
        valid_muls = re.findall(r"mul[(]\d+[,]\d+[)]", input.read())
        return str(sum((np.prod([int(num) for num in re.findall(r"\d+", mul)]) for mul in valid_muls)))

def part2(input_file: str = "./inputs/day3.txt") -> str:
    with open(input_file) as input:
        valid_instructions = re.findall(r"(mul[(]\d+[,]\d+[)])|(do\(\))|(don\'t\(\))", input.read())
        perform_mul = True
        total = 0
        for (mul, do, _) in valid_instructions:
            if mul and perform_mul:
                total += np.prod([int(num) for num in re.findall(r"\d+", mul)])
            else:
                perform_mul = (do != '')
        return str(total)

print(part1())
print(part2())