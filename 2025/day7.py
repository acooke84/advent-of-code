def split_beams(line: str, prev_beams: set[int]) -> tuple[int, set[int]]:
    next_beams = set([])
    splits = 0
    for i in prev_beams:
        if line[i] == '^':
            splits += 1
            if i-1 > 0:
                next_beams.add(i-1)
            if i+1 < len(line):
                next_beams.add(i+1)
        else:
            next_beams.add(i)
    return (splits, next_beams)

def part1(input_file: str = "./inputs/day7.txt") -> str:
    with open(input_file) as input:
        lines = input.readlines()
        beams = set([lines[0].index('S')])
        total_splits = 0
        for line in lines[1:]:
            splits, next_beams = split_beams(line, beams)
            total_splits += splits
            beams = next_beams
        return str(total_splits)

CACHE = {}

def pathfind(lines: list[str], row: int, col: int) -> int:
    if (row, col) in CACHE:
        return CACHE[(row, col)]
    if col < 0 or col >= len(lines):
        return 0
    if row+1 >= len(lines):
        return 1
    next_pos = lines[row+1][col]
    if next_pos == '^':
        # split
        node_val = pathfind(lines, row+1, col-1) + pathfind(lines, row+1, col+1)
        CACHE[(row, col)] = node_val
        return node_val
    else:
        node_val = pathfind(lines, row+1, col)
        CACHE[(row, col)] = node_val
        return node_val


def part2(input_file:str = "./inputs/day7.txt") -> str:
    with open(input_file) as input:
        lines = input.readlines()
        total_paths = pathfind(lines, 0, lines[0].index('S'))
    return str(total_paths)

print(part1())
print(part2())
