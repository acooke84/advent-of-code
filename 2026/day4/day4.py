import sys
import enum
import re
import math

class Color(enum.StrEnum):
  RED = 'r'
  ORANGE = 'o'
  YELLOW = 'y'
  GREEN = 'g'
  BLUE = 'b'
  VIOLET = 'v'

# def test_instruction(instruction_pattern: list[str], barcode: str):
#   barcode += ("?" * (len(barcode) - math.lcm(len(instruction_pattern), len(barcode))))
#   matches = re.findall(''.join(instruction_pattern), barcode)
#   return len(matches) == len(barcode) / len(instruction_pattern)

def test_instruction(instruction: str, barcode: str):
  for i in range(len(instruction)):
    for j in range(i + len(instruction), len(barcode), len(instruction)):
      if barcode[j] != '?' and barcode[j] != instruction[i]:
        return False
  return True

def optimize_print(barcode: str, instruction: str = "", i: int = 0) -> int:
  # rgbrgbrgbr -> rgb -> 3
  # ?rv -> vr -> 2
  # o??v???y -> ovyvo -> 5
  # ??bg?v?? -> bvbg -> 4
  # ??b????? -> b -> 1
  # ??? -> r -> 1
  if barcode[i] == '?':
    if any(test_instruction(instruction + c, barcode) for c in Color):
      return len(instruction) + 1
    return min(optimize_print(barcode, instruction + c, i + 1) for c in Color)
  else:
    instruction += barcode[i]
    if test_instruction(instruction, barcode):
      return len(instruction)
    return optimize_print(barcode, instruction, i + 1)

def optimize_long_print(barcodes: list[str]) -> int:
  barcode = ''.join(barcodes)
  for i in range(1, len(barcode)):
    valid_print = True
    for j in range(i):
      for k in range(j, len(barcode), i):
        if barcode[k] != '?' and barcode[k] != barcode[j]:
          valid_print = False
          break
      if not valid_print:
        break
    if valid_print:
      return i
  return 0



def main():
  with open(sys.argv[1]) as f:
    barcodes = f.read().splitlines()

  instruction_lengths = [optimize_print(barcode) for barcode in barcodes]
  total_instructions = sum(instruction_lengths)
  print("Part 1: ", total_instructions)

  print("Part 2: ", optimize_long_print(barcodes))

if __name__ == "__main__":
  main()
