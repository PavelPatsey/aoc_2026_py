import re
from collections import defaultdict, deque
from dataclasses import dataclass

"""
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""
RE_AT = re.compile(r"^(?P<target>[A-Z]+) is at (?P<x>\d+),(?P<y>\d+)$")
RE_FROM = re.compile(
    r"^(?P<target>[A-Z]+) is (?P<dx>[+-]?\d+),(?P<dy>[+-]?\d+) from (?P<from>[A-Z]+)$"
)
RE_BETWEEN = re.compile(
    r"^(?P<target>[A-Z]+) is between (?P<from1>[A-Z]+) and (?P<from2>[A-Z]+)$"
)


@dataclass
class Location:
    name: str
    x: int | None = None
    y: int | None = None


def get_data(input_file: str):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    descriptions = {}
    for desc in data:
        name, _ = desc.split(" ", 1)
        descriptions[name] = desc
    return descriptions


def get_answer(descriptions: dict[str, str]):
    start = "SHOVEL"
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
            raise AssertionError(f"Invalid instruction: {desc}")

    print(f"{visited=}")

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
            raise AssertionError(f"Invalid instruction: {desc}")

    start_loc = locations[start]
    print(f"{start_loc=}")
    return start_loc.x, start_loc.y


def main():
    file = "test_input.txt"
    descriptions = get_data(file)
    print(descriptions)
    print(get_answer(descriptions))


if __name__ == "__main__":
    main()
