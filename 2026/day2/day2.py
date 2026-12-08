import sys
from collections import defaultdict

NODES = "roygbv"

def cmp_node(node: str):
    if node == 'r':
        return 5
    elif node =='o':
        return 0
    elif node =='y':
        return 1
    elif node =='g':
        return 2
    elif node =='b':
        return 3
    else:
        return 4

class CircularIndex:
    def __init__(self, modulo: int):
        self._modulo = modulo
        self.value = 0

    def increment(self, increment_by=1) -> int:
        self.value += increment_by
        self.value %= self._modulo
        return self.value

def move_robot(instructions: str) -> int:
    steps = 0
    idx = CircularIndex(len(NODES))
    for c in instructions:
        if c == NODES[idx.value]:
            idx.increment()
            steps += 1
        while c != NODES[idx.value]:
            idx.increment()
            steps += 1

    return steps

def optimize_instructions(instructions: str) -> str:
    return ''.join(sorted(instructions, key=lambda v: cmp_node(v), reverse=True))

def main():
    with open(sys.argv[1]) as f:
        instructions = f.read().splitlines()[0]
    print("Part 1: ", move_robot(instructions))
    print("Part 2: ", move_robot(optimize_instructions(instructions)))

if __name__ == "__main__":
    main()
