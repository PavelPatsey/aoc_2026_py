import re
from collections import defaultdict, deque
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw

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


@dataclass(frozen=True)
class InstructionAt:
    target: str
    x: int
    y: int


@dataclass(frozen=True)
class InstructionFrom:
    target: str
    from_name: str
    dx: int
    dy: int


@dataclass(frozen=True)
class InstructionBetween:
    target: str
    from_name_1: str
    from_name_2: str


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
            raise AssertionError(f"Invalid instruction: {desc}")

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
    return start_loc


def make_instructions(
    data: list[str],
) -> dict[str, InstructionAt | InstructionFrom | InstructionBetween]:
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


def some_function(
    instructions: dict[str, InstructionAt | InstructionFrom | InstructionBetween],
):
    locations = {}

    def dfs(name: str) -> Location:
        if name in locations:
            return locations[name]
        inst = instructions[name]
        if isinstance(inst, InstructionAt):
            l = Location(inst.target, inst.x, inst.y)
            return l
        elif isinstance(inst, InstructionFrom):
            from_l = dfs(inst.from_name)
            x = from_l.x + inst.dx
            y = from_l.y + inst.dy
            l = Location(inst.target, x, y)
            return l
        elif isinstance(inst, InstructionBetween):
            from_l_1 = dfs(inst.from_name_1)
            from_l_2 = dfs(inst.from_name_2)
            x = (from_l_1.x + from_l_2.x) // 2
            y = (from_l_1.y + from_l_2.y) // 2
            l = Location(inst.target, x, y)
            return l
        else:
            raise AssertionError(f"Invalid instruction: {inst}")

    for target in instructions:
        l = dfs(target)
        locations[target] = l

    print(f'{locations["SHOVEL"]=}')


def make_locations(descriptions: dict[str, str]) -> dict[str, Location]:
    locations = {}
    for start in descriptions:
        try:
            loc = get_answer(descriptions, start)
            # print(f"{loc=}")
            locations[start] = loc
        except Exception as err:
            # print(f"Error: {err}")
            pass

    print(f'{locations["SHOVEL"]=}')

    return locations


def write_locations_png(
    locations: dict[str, Location],
    filename: str = "shapes.png",
    square_size: int = 10,
):
    min_x = min(p.x for p in locations.values())
    max_x = max(p.x for p in locations.values())
    min_y = min(p.y for p in locations.values())
    max_y = max(p.y for p in locations.values())
    print(f"{min_x=}")
    print(f"{max_x=}")
    print(f"{min_y=}")
    print(f"{max_y=}")

    half = max(0, (square_size - 1) // 2)
    width = max_x - min_x + 1 + half * 2
    height = max_y - min_y + 1 + half * 2

    img = Image.new("RGB", (width, height), color="black")
    draw = ImageDraw.Draw(img)

    for loc in locations.values():
        cx = loc.x - min_x + half
        cy = loc.y - min_y + half
        draw.rectangle(
            (cx - half, cy - half, cx + half, cy + half),
            fill="white",
        )

    out_path = Path(filename).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path)
    print(f"Save picture: {out_path}")


def main():
    file = "input.txt"
    data = get_data(file)
    descriptions = {desc.split(" ", 1)[0]: desc for desc in data}

    start = "SHOVEL"
    start_location = get_answer(descriptions, start)
    print(f"{start_location.x},{start_location.y}")

    # instructions = make_instructions(data)
    # some_function(instructions)

    locations = make_locations(descriptions)
    write_locations_png(locations)


if __name__ == "__main__":
    main()
