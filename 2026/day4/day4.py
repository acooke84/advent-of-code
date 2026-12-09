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

def test_instruction(instruction_pattern: list[str], barcode: str):
  barcode += ("?" * len(barcode) - math.lcm(len(instruction_pattern), len(barcode)))
  matches = re.search(''.join(instruction_pattern), barcode)
  return len(matches) == len(barcode) / len(instruction_pattern)

def optimize_print(barcode: str) -> int:
  # rgbrgbrgbr -> rgb -> 3
  # ?rv -> vr -> 2
  # o??v???y -> ovyvo -> 5
  # ??bg?v?? -> bvbg -> 4
  # ??b????? -> b -> 1
  # ??? -> r -> 1

  instruction = ""
  instruction_pattern = []
  for i in range(len(barcode)):
    c = barcode[i]
    if c == '?':
      pass
    else:
      instruction += c
      instruction_pattern += "[{c}?]"

  def optimize_print(barcode: str) -> int:
    instruction = ""
    for i in range(len(barcode)):
      if barcode[i] == '?':
        pass
      else:
        instruction += barcode[i]
        successful_pattern = True
        for j in range(i+1, len(barcode), len(instruction)):
          if barcode[j, j + len(instruction)] != instruction:
            successful_pattern = False
            break
        if successful_pattern:
          return len(instruction)
    return len(instruction)
      

def main():
  with open(sys.argv[1]) as f:
    barcodes = f.read().splitlines()

  total_instructions = sum(optimize_print(barcode) for barcode in barcodes)
  print("Part 1: ", total_instructions)
