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


def make_equations(
    data: list[str],
) -> dict:
    instructions = {}
    for desc in data:
        if "is at" in desc:
            m = RE_AT.match(desc)
            assert m is not None
            target = m.group("target")
            x = int(m.group("x"))
            y = int(m.group("y"))
            instr = InstructionAt(target, x, y)
            instructions[target] = instr
        elif "from" in desc:
            m = RE_FROM.match(desc)
            assert m is not None
            target = m.group("target")
            from_name = m.group("from")
            dx = int(m.group("dx"))
            dy = int(m.group("dy"))
            instr = InstructionFrom(target, from_name, dx, dy)
            instructions[target] = instr
        elif "is between" in desc:
            m = RE_BETWEEN.match(desc)
            assert m is not None
            target = m.group("target")
            from1 = m.group("from1")
            from2 = m.group("from2")
            instr = InstructionBetween(target, from1, from2)
            instructions[target] = instr
        else:
            raise AssertionError(f"Invalid instruction: {desc}")

    return instructions


def get_answer_2(descriptions: dict[str, str]):
    pass


def main():
    file = "input.txt"
    data = get_data(file)
    descriptions = {desc.split(" ", 1)[0]: desc for desc in data}

    start = "SHOVEL"
    start_location = get_answer(descriptions, start)
    print(f"{start_location.x},{start_location.y}")


if __name__ == "__main__":
    main()
