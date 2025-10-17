def count_xmas(x: int, y: int, lines: list[str]) -> int:
    xmas_count = 0
    for dir in [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]:
        cur_x, cur_y = x, y
        is_xmas = True
        for letter in ['X', 'M', 'A', 'S']:
            if cur_x < 0 or cur_x >= len(lines) or cur_y < 0 or cur_y >= len(lines[0]):
                is_xmas = False
                break
            if lines[cur_x][cur_y] != letter:
                is_xmas = False
                break
            cur_x += dir[0]
            cur_y += dir[1]
        xmas_count += is_xmas
    return xmas_count

def count_x_mas(x: int, y: int, lines: list[str]) -> int:
    if lines[x][y] != 'A':
        return 0
    for dir in [(1, 1), (1, -1)]:
        (x_pos, y_pos) = (x + dir[0], y + dir[1])
        (x_neg, y_neg) = (x - dir[0], y - dir[1])
        if set([lines[x_pos][y_pos], lines[x_neg][y_neg]]) != set(['M', 'S']):
            return 0
    return 1

def part1(input_file: str = "./inputs/day4.txt") -> str:
    with open(input_file) as input:
        lines = input.readlines()
        return str(sum([sum([count_xmas(x, y, lines) for y in range(len(line))]) for x, line in enumerate(lines)]))
                
def part2(input_file: str = "./inputs/day4.txt") -> str:
    with open(input_file) as input:
        lines = input.readlines()
        return str(sum([sum([count_x_mas(x, y, lines) for y in range(1, len(lines[x])-1)]) for x in range(1, len(lines)-1)]))

print(part1())
print(part2())