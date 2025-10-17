from collections import defaultdict
import numpy as np

def part1(input_file: str = "./inputs/day1.txt") -> str:
    with open(input_file) as input:
        columns = np.array([[int(num.strip()) for num in line.split()] for line in input.readlines()])
        columns.sort(axis=0)
        return str(sum(abs(col[0] - col[1]) for col in columns))
    
def part2(input_file: str = "./inputs/day1.txt") -> str:
    with open(input_file) as input:
        counts = defaultdict(lambda: [0, 0])
        for line in input.readlines():
            (first, second) = (int(num) for num in line.split())
            counts[first][0] += 1
            counts[second][1] += 1
        return str(sum([k * v[0] * v[1] for k, v in counts.items()]))


print(part1())
print(part2())