from collections import defaultdict
from typing import NamedTuple, Collection
import math

class Point(NamedTuple):
    x: int
    y: int
    z: int

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y, self.z - other.z)

class Edge:
    def __init__(self, p1: Point, p2: Point):
        self.p1 = p1
        self.p2 = p2

    def __eq__(self, other):
        if not isinstance(other, Edge):
            return False

        return (other.p1 == self.p1 and other.p2 == self.p2) or (other.p2 == self.p1 and other.p1 == self.p2)

    def __hash__(self) -> int:
        return hash(frozenset([self.p1, self.p2]))

class SpatialGraph:
    def __init__(self):
        self.points: set[Point] = set([])
        self.edges: dict[Edge, float] = {}
        self.dist_index: dict[float, list[Edge]] = defaultdict(list) 

    def add(self, point: Point):
        for other in self.points:
            dif = point - other
            dist = math.sqrt(dif.x * dif.x + dif.y * dif.y + dif.z * dif.z)
            edge = Edge(point, other)
            self.edges[edge] = dist
            self.dist_index[dist].append(edge)
        self.points.add(point)

    def add_all(self, points: Collection[Point]):
        for point in points:
            self.add(point)

    def has_edge(self, edge: Edge) -> bool:
        return edge in self.edges.keys()

    def has_point(self, point: Point) -> bool:
        return point in self.points

def part1(input_file: str = "./inputs/day8.txt") -> str:
    with open(input_file) as input:
        graph = SpatialGraph()
        subgraphs: list[SpatialGraph] = []
        lines = input.readlines()
        max_joins = len(lines)
        for line in lines:
            (x, y, z) = line.split(',')
            graph.add(Point(int(x), int(y), int(z)))
        
        sorted_dists = graph.dist_index.keys()
        sorted(sorted_dists, reverse=True)
        joins = 0
        for dist in sorted_dists:
            print(dist)
            if joins >= max_joins:
                break
            edges_to_join = graph.dist_index[dist]
            for edge in edges_to_join:
                if joins >= max_joins:
                    break
                found = False
                for subgraph in subgraphs:
                    has_p1 = subgraph.has_point(edge.p1)
                    has_p2 = subgraph.has_point(edge.p2)
                    if has_p1 and not has_p2:
                        found = True
                        subgraph.add(edge.p1)
                        break
                    elif has_p2 and not has_p1:
                        found = True
                        subgraph.add(edge.p2)
                        break
                if not found:
                    subgraph = SpatialGraph()
                    subgraph.add_all([edge.p1, edge.p2])
                    subgraphs.append(subgraph)

        counts = [len(subgraph.points) for subgraph in subgraphs]
        sorted(counts, reverse=True)
        print(counts[:3])
        return str(counts[0] * counts[1] * counts[2])
        

print(part1())
