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

def optimize_print(barcode: str) -> int:
  for i in range(1, len(barcode)):
    valid_print = True
    for j in range(i):
      candidates = set(barcode[k] for k in range(j, len(barcode), i))
      valid_print = len(candidates) <= 2
      if not valid_print:
        break
    if valid_print:
      return i
  return len(barcode)


def main():
  with open(sys.argv[1]) as f:
    barcodes = f.read().splitlines()

  instruction_lengths = [optimize_print(barcode) for barcode in barcodes]
  total_instructions = sum(instruction_lengths)
  print("Part 1: ", total_instructions)

  print("Part 2: ", optimize_print(''.join(barcodes)))

if __name__ == "__main__":
  main()
