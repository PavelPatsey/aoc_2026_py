import re
from collections import deque
from dataclasses import dataclass

RE_AT = re.compile(r"^(?P<target>[A-Z]+) is at (?P<x>\d+),(?P<y>\d+)$")
RE_FROM = re.compile(
    r"^(?P<target>[A-Z]+) is (?P<dx>[+-]?\d+),(?P<dy>[+-]?\d+) from (?P<from>[A-Z]+)$"
)
RE_BETWEEN = re.compile(
    r"^(?P<target>[A-Z]+) is between (?P<from1>[A-Z]+) and (?P<from2>[A-Z]+)$"
)


@dataclass(frozen=True)
class Location:
    name: str
    x: int
    y: int


def get_data(input_file: str) -> list[str]:
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    return data


def get_answer(descriptions: dict[str, str], start: str) -> Location:
    visited = [start]
    queue = deque([start])

    while queue:
        name = queue.popleft()
        desc = descriptions[name]
        if "is at" in desc:
            m = RE_AT.match(desc)
            assert m is not None
            target = m.group("target")
            assert target == name
        elif "from" in desc:
            m = RE_FROM.match(desc)
            assert m is not None
            target = m.group("target")
            assert target == name
            from_name = m.group("from")
            queue.append(from_name)
            visited.append(from_name)
        elif "is between" in desc:
            m = RE_BETWEEN.match(desc)
            assert m is not None
            target = m.group("target")
            assert target == name
            from_1 = m.group("from1")
            from_2 = m.group("from2")
            queue.append(from_1)
            queue.append(from_2)
            visited.append(from_1)
            visited.append(from_2)
        else:
            raise ValueError(f"Invalid instruction: {desc}")

    locations = {}
    for name in reversed(visited):
        desc = descriptions[name]
        if "is at" in desc:
            m = RE_AT.match(desc)
            assert m is not None
            target = m.group("target")
            assert target == name
            x = int(m.group("x"))
            y = int(m.group("y"))
            locations[name] = Location(name, x, y)
        elif "from" in desc:
            m = RE_FROM.match(desc)
            assert m is not None
            target = m.group("target")
            assert target == name
            from_name = m.group("from")
            dx = int(m.group("dx"))
            dy = int(m.group("dy"))
            from_loc = locations[from_name]
            x = from_loc.x + dx
            y = from_loc.y + dy
            locations[name] = Location(name, x, y)
        elif "is between" in desc:
            m = RE_BETWEEN.match(desc)
            assert m is not None
            target = m.group("target")
            assert target == name
            from_1 = m.group("from1")
            from_2 = m.group("from2")
            from_1_loc = locations[from_1]
            from_2_loc = locations[from_2]
            x = (from_1_loc.x + from_2_loc.x) // 2
            y = (from_1_loc.y + from_2_loc.y) // 2
            locations[name] = Location(name, x, y)
        else:
            raise ValueError(f"Invalid instruction: {desc}")

    start_loc = locations[start]
    return start_loc


def parse_equations(lines: list[str]) -> dict[str, list[tuple[dict, int]]]:
    """
    A - 2B = 15
    1*A + -2*B = 15
    {"A":1, "B":-2}, 15
    ^                ^
    coefficients     constant
    """
    equations = {
        "x": [],
        "y": [],
    }
    for line in lines:
        if "is at" in line:
            m = RE_AT.match(line)
            assert m is not None
            target = m.group("target")
            x = int(m.group("x"))
            y = int(m.group("y"))
            x_equation = {target: 1}, x
            y_equation = {target: 1}, y
            equations["x"].append(x_equation)
            equations["y"].append(y_equation)
        elif "from" in line:
            m = RE_FROM.match(line)
            assert m is not None
            target = m.group("target")
            from_name = m.group("from")
            dx = int(m.group("dx"))
            dy = int(m.group("dy"))
            x_equation = {target: 1, from_name: -1}, dx
            y_equation = {target: 1, from_name: -1}, dy
            equations["x"].append(x_equation)
            equations["y"].append(y_equation)
        elif "is between" in line:
            m = RE_BETWEEN.match(line)
            assert m is not None
            target = m.group("target")
            from1 = m.group("from1")
            from2 = m.group("from2")
            x_equation = {target: 2, from1: -1, from2: -1}, 0
            y_equation = {target: 2, from1: -1, from2: -1}, 0
            equations["x"].append(x_equation)
            equations["y"].append(y_equation)
        else:
            raise ValueError(f"Invalid line: {line}")

    return equations


def get_answer_2(data: list[str]):
    equations = parse_equations(data)
    for eq in equations["x"]:
        print(f"{eq=}")


def main():
    file = "input.txt"
    data = get_data(file)
    descriptions = {desc.split(" ", 1)[0]: desc for desc in data}

    start = "SHOVEL"
    start_location = get_answer(descriptions, start)
    print(f"{start}={start_location.x},{start_location.y}")

    get_answer_2(data)


if __name__ == "__main__":
    main()
