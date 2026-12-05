from collections import deque
from itertools import product


def get_buttons(input_file) -> deque[str]:
    with open(input_file, "r") as file:
        data = file.read().strip().split()
    buttons = [x.strip("[]") for x in data]
    return deque(buttons)


def process_buttons(acc: int, buttons: deque[str]) -> int:
    if len(buttons) == 0:
        return acc
    but = buttons.popleft()
    if but.isdigit():
        acc = acc * 10 + int(but)
        return process_buttons(acc, buttons)
    if "*" in but:
        num = int(but[1:])
        acc = acc * num
        return process_buttons(acc, buttons)
    if "/" in but:
        num = int(but[1:])
        acc = acc // num
        return process_buttons(acc, buttons)
    if "->" in but:
        acc_str = str(acc)
        old, new = but.split("->")
        new_acc = acc_str.replace(old, new)
        acc = int(new_acc)
        return process_buttons(acc, buttons)
    if "oct" in but:
        acc = int(oct(acc)[2:])
        return process_buttons(acc, buttons)
    if "bksp" in but:
        acc = acc // 10
        return process_buttons(acc, buttons)
    else:
        raise AssertionError("error case")


def get_answer(buttons: list[str]):
    res = set()
    for i in range(1, 4):
        for comb in product(buttons, repeat=i):
            r = process_buttons(0, deque(comb))
            res.add(r)
    return sum(res)


def main():
    file = "input.txt"
    buttons = get_buttons(file)
    print(buttons)
    print(get_answer(buttons))


if __name__ == "__main__":
    assert process_buttons(0, deque(["9", "oct", "bksp"])) == 1
    assert process_buttons(0, deque(["9", "/2", "/2"])) == 2
    assert process_buttons(0, deque(["9", "/2"])) == 4
    assert process_buttons(0, deque(["9", "*9", "bksp"])) == 8
    assert process_buttons(0, deque(["9", "*9", "1->9"])) == 89
    assert process_buttons(0, deque(["9", "oct", "9"])) == 119
    assert process_buttons(0, deque(["9", "*9"])) == 81

    main()
