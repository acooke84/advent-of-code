def in_range(id_range: tuple[int, int], num: int) -> bool:
    return num >= id_range[0] and num <= id_range[1]

def part1(input_file: str = "./inputs/day5.txt") -> str:
    with open(input_file) as file:
        fresh_ranges: list[tuple[int, int]] = []
        line = file.readline()
        while line and len(line.strip()) > 0:
            start, stop = line.strip().split('-')
            fresh_ranges.append((int(start), int(stop)))
            line = file.readline()

        line = file.readline()
        fresh_count = 0
        while line and len(line.strip()) > 0:
            fresh_count += (1 if any([in_range(r, int(line.strip())) for r in fresh_ranges]) else 0)
            line = file.readline()

    return str(fresh_count)

def combine_ranges(range_one: tuple[int, int], range_two: tuple[int, int]) -> tuple[int, int] | None:
    if range_one[1] >= range_two[0] or range_two[1] >= range_one[0]:
        return (min(range_one[0], range_two[0]), max(range_one[1], range_two[1]))
    else:
        return None

def part2(input_file: str = "./inputs/day5.txt") -> str:
    with open(input_file) as file:
        fresh_ranges: list[tuple[int, int]] = []
        line = file.readline()
        while line and len(line.strip()) > 0:
            start, stop = line.strip().split('-')
            fresh_ranges.append((int(start), int(stop)))
            line = file.readline()

        fresh_ranges.sort(key=lambda tup: tup[0])
        fresh_id_count: int = 0
        i = 0
        while i < len(fresh_ranges):
            range_bottom = fresh_ranges[i][0]
            range_top = fresh_ranges[i][1]
            j = i + 1
            #print(f"RANGE_BOTTOM: {range_bottom}")
            while j < len(fresh_ranges) and (fresh_ranges[j][0] <= range_top):
                #print(f"  > {fresh_ranges[j]}")
                range_top = max(range_top, fresh_ranges[j][1])
                i = j
                j += 1
            #print(f"RANGE_TOP: {range_top}")
            #print("========")

            fresh_id_count += (range_top - range_bottom) + 1
            i += 1

    return str(fresh_id_count)

print(part1())
print(part2())
