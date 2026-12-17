from abc import ABC, abstractmethod
import sys
from collections import defaultdict

ADD_REGEX = "/[[0-9]+/]"
MULT_REGEX = "/[/*[0-9]+/]"
DIV_REGEX = "/[//[0-9]+/]"
REP_REGEX = "/[[0-9]+/-/>[0-9]+/]"
OCT_REGEX = "/[oct/]"
BKSP_REGEX = "/[bksp/]"

class Button(ABC):
    def safe_press(self, display_value: int) -> int:
        value = self.press(display_value)
        if value > 9999:
            return display_value
        return value

    @abstractmethod
    def press(self, display_value: int) -> int:
        pass

class AddButton(Button):
    def __init__(self, a: int):
        self._a = a

    def press(self, display_value: int) -> int:
        if display_value == 0:
            return self._a
        return display_value * 10 + self._a

    def __str__(self) -> str:
        return f"AddButton({self._a})"

class MultButton(Button):
    def __init__(self, a: int):
        self._a = a

    def press(self, display_value: int) -> int:
        return display_value * self._a

    def __str__(self) -> str:
        return f"MultButton({self._a})"

class DivButton(Button):
    def __init__(self, a: int):
        self._a = a

    def press(self, display_value: int) -> int:
        return display_value // self._a

    def __str__(self) -> str:
        return f"DivButton({self._a})"

class RepButton(Button):
    def __init__(self, a: str, b: str):
        self._a = a
        self._b = b

    def press(self, display_value: int) -> int:
        return int(str(display_value).replace(self._a, self._b))

    def __str__(self) -> str:
        return f"RepButton({self._a}, {self._b})"

class OctButton(Button):
    def press(self, display_value: int) -> int:
        return int(oct(display_value)[2:])

    def __str__(self) -> str:
        return f"OctButton()"

class BkspButton(Button):
    def press(self, display_value: int) -> int:
        if display_value < 10:
            return 0
        return display_value // 10

    def __str__(self) -> str:
        return f"BkspButton()"

def press_button():
    pass

def main():
    with open(sys.argv[1]) as f:
        button_strs = f.read().splitlines()[0].split(" ")

    buttons = []
    for button_str in button_strs:
        if button_str[1] == "*":
            buttons.append(MultButton(int(button_str[2:-1])))
        elif button_str[1] == "/":
            buttons.append(DivButton(int(button_str[2:-1])))
        elif button_str.find("-") >= 0:
            dash_idx = button_str.find("-")
            buttons.append(RepButton(button_str[1:dash_idx], button_str[dash_idx+2:-1]))
        elif button_str == "[oct]":
            buttons.append(OctButton())
        elif button_str == "[bksp]":
            buttons.append(BkspButton())
        else:
            buttons.append(AddButton(int(button_str[1:-1])))

    possible_values = set()

    for button_1 in buttons:
        for button_2 in buttons:
            for button_3 in buttons:
                val_1 = button_1.press(0)
                val_2 = button_2.press(val_1)
                val_3 = button_3.press(val_2)
                possible_values.update((val_1, val_2, val_3))

    print("Part 1: ", sum(possible_values))

    all_possible_values = set([0])
    button_history = defaultdict(set)
    press_count = 1
    value_queue = set([0])
    while len(value_queue) != 0:
        for value in value_queue:
            for button in buttons:
                button_history[press_count].add(button.safe_press(value))
        value_queue.update(button_history[press_count])
        value_queue -= all_possible_values
        all_possible_values.update(button_history[press_count])
        press_count += 1

    print("Part 2: ", sum(all_possible_values))

if __name__ == "__main__":
    main()
