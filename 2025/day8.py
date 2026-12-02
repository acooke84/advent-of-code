import math
from typing import NamedTuple

Point = tuple[int, int, int]

class Subgraph(NamedTuple):
    parent: Point
    graph: set[Point]

def compute_distance(p1: Point, p2: Point):
    x_diff = abs(p1[0] - p2[0])
    y_diff = abs(p1[1] - p2[1])
    z_diff = abs(p1[2] - p2[2])

    return math.sqrt(x_diff * x_diff + y_diff * y_diff + z_diff * z_diff)

def part1(input_file: str = "./inputs/day8.txt") -> str:
    with open(input_file) as input:
        points: set[Point] = set([])
        distances: dict[float, tuple[Point, Point]] = {}
        subgraphs: dict[Point, Subgraph] = {}

        lines = input.readlines()
        for line in lines:
            point: Point = tuple(int(p) for p in line.split(','))
            for other in points:
                distances[compute_distance(point, other)] = (point, other)
            points.add(point)
            subgraphs[point] = Subgraph(point, set([point]))
            
        ordered_distances = sorted(list(distances.keys()))
        connections_made = 0
        i = 0
        while connections_made < 1000:
            to_join = distances[ordered_distances[i]]
            first_graph = subgraphs[to_join[0]].graph
            second_graph = subgraphs[to_join[1]].graph
            merged_graph = first_graph.union(second_graph)
            for point in merged_graph:
                subgraphs[point] = Subgraph(to_join[0], merged_graph)
            connections_made += 1
            i += 1
        
        filtered_subgraphs = { s.parent: s.graph for s in subgraphs.values() }
        sorted_subgraphs = sorted(filtered_subgraphs.values(), key=lambda l: len(l), reverse=True)
        return len(sorted_subgraphs[0]) * len(sorted_subgraphs[1]) * len(sorted_subgraphs[2])

def part2(input_file: str = "./inputs/day8.txt") -> str:
    with open(input_file) as input:
        points: set[Point] = set([])
        distances: dict[float, tuple[Point, Point]] = {}
        subgraphs: dict[Point, Subgraph] = {}

        lines = input.readlines()
        for line in lines:
            point: Point = tuple(int(p) for p in line.split(','))
            for other in points:
                distances[compute_distance(point, other)] = (point, other)
            points.add(point)
            subgraphs[point] = Subgraph(point, set([point]))
            
        ordered_distances = sorted(list(distances.keys()))
        all_connected = False
        last_pair = None
        i = 0
        while not all_connected:
            last_pair = distances[ordered_distances[i]]
            first_graph = subgraphs[last_pair[0]].graph
            second_graph = subgraphs[last_pair[1]].graph
            merged_graph = first_graph.union(second_graph)
            all_connected = len(merged_graph) == len(lines)
            for point in merged_graph:
                subgraphs[point] = Subgraph(last_pair[0], merged_graph)
            i += 1
        
        return last_pair[0][0] * last_pair[1][0]

print(part1())
print(part2())
