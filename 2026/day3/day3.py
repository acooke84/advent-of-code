import sys

def check_squares(h: int, w:int, grid: list[str]) -> int:
    num_squares = 0
    for offset in range(1, len(grid[h]) - w):
        if h + offset >= len(grid):
            continue
        if grid[h][w + offset] == '#':
            num_squares += grid[h + offset][w] == '#' and grid[h + offset][w + offset] == '#'
    return num_squares

def check_rotated_squares(h: int, w: int, grid: list[str]) -> int:
    # check all rotated squares below h on the y-axis - we assume
    # h, w is the coordinate of the top-most # in the square
    num_squares = 0
    for h_n in range(h + 1, len(grid)):
        for w_n in range(len(grid[h_n])):
            if grid[h_n][w_n] == '#': # candidate
                offset_w = w - w_n
                offset_h = h - h_n
                try: num_squares += grid[h_n + offset_w][w_n - offset_h] == '#' and grid[h + offset_w][w - offset_h] == '#'
                except: pass
    return num_squares



def main():
    with open(sys.argv[1]) as f:
        grid = f.read().splitlines()
    height = len(grid)
    width = len(grid[0])

    total_squares = 0
    rotated_squares = 0

    for h in range(height-1):
        for w in range(width-1):
            if grid[h][w] == '#':
                total_squares += check_squares(h, w, grid)
                rotated_squares += check_rotated_squares(h, w, grid)

    print("Part 1: ", total_squares)
    print("Part 2: ", total_squares + rotated_squares)

if __name__ == "__main__":
    main()
