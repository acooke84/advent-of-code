

def part1(input_file: str = "./inputs/day4.txt") -> str:
    with open(input_file) as input:
        accessible_rolls = 0
        map = [line.strip() for line in input.readlines()]
        for i in range(len(map)):
            for j in range(len(map[0])):
                if map[i][j] == '@':
                    adjacent_rolls = 0
                    for l in range(i-1, i+2):
                        for k in range(j-1, j+2):
                            if l >= 0 and l < len(map) and k >= 0 and k < len(map[0]) and not (l == i and k == j):
                                adjacent_rolls += (1 if map[l][k] == '@' else 0)
                    accessible_rolls += (1 if adjacent_rolls < 4 else 0)
        return str(accessible_rolls)

def part2(input_file: str = "./inputs/day4.txt") -> str:
    with open(input_file) as input:
        map = [[c for c in line.strip()] for line in input.readlines()]
        total_rolls_removed = 0
        rolls_removed = 1
        while rolls_removed > 0:
            rolls_removed = 0
            for i in range(len(map)):
                for j in range(len(map[0])):
                    if map[i][j] == '@':
                        adjacent_rolls = 0
                        for l in range(i-1, i+2):
                            for k in range(j-1, j+2):
                                if l >= 0 and l < len(map) and k >= 0 and k < len(map[0]) and not (l == i and k == j):
                                    adjacent_rolls += (1 if map[l][k] == '@' else 0)
                        if adjacent_rolls < 4:
                            rolls_removed += 1
                            map[i][j] = '.'
            total_rolls_removed += rolls_removed

        return str(total_rolls_removed)

print(part1())
print(part2())
