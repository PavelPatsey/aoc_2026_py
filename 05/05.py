import sys
from collections import deque
from itertools import product
from typing import Iterable

sys.setrecursionlimit(10_000)


def get_buttons(input_file) -> list[str]:
    with open(input_file, "r") as file:
        data = file.read().strip().split()
    return [x.strip("[]") for x in data]


def press(value: int, button: str) -> int:
    if button.isdigit():
        return value * 10 + int(button)
    if "*" in button:
        num = int(button[1:])
        return value * num
    if "/" in button:
        num = int(button[1:])
        return value // num
    if "->" in button:
        acc_str = str(value)
        old, new = button.split("->")
        new_value = acc_str.replace(old, new)
        return int(new_value)
    if "oct" in button:
        return int(oct(value)[2:])
    if "bksp" in button:
        return value // 10
    else:
        raise AssertionError("error case")


def process_buttons(buttons: Iterable[str]) -> int:
    res = 0
    for button in buttons:
        res = press(res, button)
    return res


def get_answer(buttons: list[str]) -> int:
    res = set()
    for i in range(1, 4):
        for comb in product(buttons, repeat=i):
            r = process_buttons(comb)
            res.add(r)
    return sum(res)


def get_answer_2(buttons: list[str]):
    visited = set()

    def dfs(value: int) -> None:
        if value > 9999:
            return
        if value in visited:
            return
        visited.add(value)
        for button in buttons:
            new_value = press(value, button)
            dfs(new_value)

    dfs(0)
    return sum(visited)


def main():
    file = "input.txt"
    buttons = get_buttons(file)
    print(buttons)
    print(get_answer(buttons))
    print(get_answer_2(buttons))


if __name__ == "__main__":
    assert process_buttons(["9", "oct", "bksp"]) == 1
    assert process_buttons(["9", "/2", "/2"]) == 2
    assert process_buttons(["9", "/2"]) == 4
    assert process_buttons(["9", "*9", "bksp"]) == 8
    assert process_buttons(["9", "*9", "1->9"]) == 89
    assert process_buttons(["9", "oct", "9"]) == 119
    assert process_buttons(["9", "*9"]) == 81

    main()
