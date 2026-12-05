import sys
from collections import deque
from itertools import product
from typing import Iterable

from utils import timer

sys.setrecursionlimit(10_000)


def get_buttons(input_file: str) -> list[str]:
    with open(input_file, "r") as file:
        data = file.read().strip().split()
    return [x.strip("[]") for x in data]


def press(value: int, button: str) -> int:
    if button.isdigit():
        return value * 10 + int(button)
    elif "*" in button:
        num = int(button[1:])
        return value * num
    elif "/" in button:
        num = int(button[1:])
        return value // num
    elif "->" in button:
        acc_str = str(value)
        old, new = button.split("->")
        replaced = acc_str.replace(old, new)
        return int(replaced)
    elif "oct" in button:
        return int(oct(value)[2:])
    elif "bksp" in button:
        return value // 10
    else:
        raise AssertionError("Error case!")


def press_sequence(sequence: Iterable[str]) -> int:
    res = 0
    for button in sequence:
        res = press(res, button)
    return res


@timer
def get_answer(buttons: list[str]) -> int:
    res = set()
    for i in range(1, 4):
        for comb in product(buttons, repeat=i):
            r = press_sequence(comb)
            res.add(r)
    return sum(res)


@timer
def get_answer_2_dfs(buttons: list[str]) -> int:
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


@timer
def get_answer_2_bfs(buttons: list[str]) -> int:
    visited = {0}
    queue = deque([0])

    while queue:
        value = queue.popleft()
        for button in buttons:
            new_value = press(value, button)
            if new_value <= 9999 and new_value not in visited:
                visited.add(new_value)
                queue.append(new_value)

    return sum(visited)


def main():
    file = "input.txt"
    buttons = get_buttons(file)
    print(buttons)
    print(get_answer(buttons))
    print(get_answer_2_dfs(buttons))
    print(get_answer_2_bfs(buttons))


if __name__ == "__main__":
    assert press_sequence(["9", "oct", "bksp"]) == 1
    assert press_sequence(["9", "/2", "/2"]) == 2
    assert press_sequence(["9", "/2"]) == 4
    assert press_sequence(["9", "*9", "bksp"]) == 8
    assert press_sequence(["9", "*9", "1->9"]) == 89
    assert press_sequence(["9", "oct", "9"]) == 119
    assert press_sequence(["9", "*9"]) == 81

    main()
