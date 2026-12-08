from typing import NamedTuple

class Point(NamedTuple):
    x: int
    y: int

def compute_area(point_pair: tuple[Point, Point]):
    return (abs(point_pair[0].x - point_pair[1].x) + 1) * (abs(point_pair[0].y - point_pair[1].y) + 1)

def part1(input_file: str = "./inputs/day9.txt") -> str:
    with open(input_file) as input:
        points: set[Point] = set([])
        point_pairs: set[tuple[Point, Point]] = set([])
        lines = input.readlines()
        for line in lines:
            x, y = line.split(',')
            points.add(Point(x=int(x), y=int(y)))
        for point in points:
            for other in points:
                if point != other:
                    point_pairs.add((other, point))

        areas = sorted([compute_area(p) for p in point_pairs])
        return areas[-1]
    
def part2(input_file: str = "./inputs/day9.txt") -> str:
    pass

print(part1())