from functools import cmp_to_key

def part1(input_file: str = "./inputs/day5.txt") -> str:
    with open(input_file) as input:
        rules: set[tuple[int, int]] = set()
        processing_rules = True
        valid_lines = 0
        for line in input.readlines():
            if not line.strip():
                processing_rules = False
                continue
            if processing_rules:
                a, b = line.split('|')
                rules.add((int(b), int(a)))
            else:
                nums = [int(num) for num in line.split(',')]
                valid = True
                for i in range(len(nums) - 1):
                    for j in range(i, len(nums)):
                        if (nums[i], nums[j]) in rules:
                            valid = False
                valid_lines += nums[len(nums) // 2] if valid else 0
    return str(valid_lines)

def part2(input_file: str = "./inputs/day5.txt") -> str:
    with open(input_file) as input:
        rules: set[tuple[int, int]] = set()
        processing_rules = True
        valid_lines = 0
        def rules_cmp(a: int, b: int):
            if (a, b) in rules:
                return -1
            elif (b, a) in rules:
                return 1
            else:
                return 0
        for line in input.readlines():
            if not line.strip():
                processing_rules = False
                continue
            if processing_rules:
                a, b = line.split('|')
                rules.add((int(b), int(a)))
            else:
                nums = [int(num) for num in line.split(',')]
                valid = True
                ordered = sorted(nums, key=cmp_to_key(rules_cmp))
                
                valid_lines += ordered[len(ordered) // 2] if ordered != nums else 0
    return str(valid_lines)

print(part1())
print(part2())