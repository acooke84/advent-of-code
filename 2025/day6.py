import math

def part1(input_file: str = "./inputs/day6.txt") -> str:
    with open(input_file) as input:
        lines = input.readlines()
        parsed_lines = [line.split() for line in lines]
        sum = 0
        for i in range(len(parsed_lines[0])):
            term_a = parsed_lines[0][i]
            term_b = parsed_lines[1][i]
            term_c = parsed_lines[2][i]
            term_d = parsed_lines[3][i]
            alg_symbol = parsed_lines[4][i]

            if alg_symbol == '+':
                sum += int(term_a) + int(term_b) + int(term_c) + int(term_d)
            else:
                sum += (int(term_a) * int(term_b) * int(term_c) * int(term_d))
    
    return str(sum)

def stoi(c: str) -> int:
    return 0 if c == ' ' else int(c)

def part2(input_file:str = "./inputs/day6.txt") -> str:
    with open(input_file) as input:
        total = 0
        lines = input.readlines()
        symbols = lines[4]
        i = 0
        while i < len(symbols):
            if i != ' ':
                # we have a problem!
                j = i
                nums = []
                while j < len(symbols) and (j == i or symbols[j] == ' '):
                    digits = [ stoi(lines[0][j]), stoi(lines[1][j]), stoi(lines[2][j]), stoi(lines[3][j]) ]
                    print(digits)
                    nz = 0
                    for l in range(len(digits)-1, -1, -1):
                        if digits[l] != 0:
                            nz = l
                            break
                    factor = 1
                    cur_num = 0
                    for l in range(nz, -1, -1):
                        cur_num += factor * digits[l]
                        factor *= 10
                    j += 1
                    if cur_num != 0: nums.append(cur_num)
                print(symbols[i], ": ", nums)
                if symbols[i] == '+':
                    total += sum(nums)
                else:
                    total += math.prod(nums)
                i = j
            else:
                i += 1
        
        return str(total)
                
print(part1())
print(part2())