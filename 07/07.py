import re
from collections import deque
from dataclasses import dataclass
from fractions import Fraction

from z3 import Real, Solver, Sum, sat

from utils import timer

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


@timer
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


def parse_equations(
    lines: list[str],
) -> tuple[list[tuple[dict, int]], list[tuple[dict, int]]]:
    """
    A - 2B = 15
    1*A + -2*B = 15
    {"A":1, "B":-2}, 15
    ^                ^
    coefficients     constant
    """
    x_equations = []
    y_equations = []
    for line in lines:
        if "is at" in line:
            m = RE_AT.match(line)
            assert m is not None
            target = m.group("target")
            x = int(m.group("x"))
            y = int(m.group("y"))
            x_eq = {target: 1}, x
            y_eq = {target: 1}, y
            x_equations.append(x_eq)
            y_equations.append(y_eq)
        elif "from" in line:
            m = RE_FROM.match(line)
            assert m is not None
            target = m.group("target")
            from_name = m.group("from")
            dx = int(m.group("dx"))
            dy = int(m.group("dy"))
            x_eq = {target: 1, from_name: -1}, dx
            y_eq = {target: 1, from_name: -1}, dy
            x_equations.append(x_eq)
            y_equations.append(y_eq)
        elif "is between" in line:
            m = RE_BETWEEN.match(line)
            assert m is not None
            target = m.group("target")
            from1 = m.group("from1")
            from2 = m.group("from2")
            x_eq = {target: 2, from1: -1, from2: -1}, 0
            y_eq = {target: 2, from1: -1, from2: -1}, 0
            x_equations.append(x_eq)
            y_equations.append(y_eq)
        else:
            raise ValueError(f"Invalid line: {line}")

    return x_equations, y_equations


def solve_equations(input_equations: list[tuple[dict, int]], target: str):
    equations = []
    for coefficients, constant in input_equations:
        equations.append(({k: Fraction(v) for k, v in coefficients.items()}, constant))

    while equations:
        coefficients_0, constant_0 = equations.pop()

        if len(coefficients_0) == 1 and target in coefficients_0:
            return int(constant_0 / coefficients_0[target])

        sub_key = next(k for k in coefficients_0 if k != target)
        sub_coeff = coefficients_0.pop(sub_key)
        sub_const = constant_0 / sub_coeff
        sub_coefficients = {k: v / sub_coeff for k, v in coefficients_0.items()}

        new_equations = []
        for coefficients, constant in equations:
            cur_sub_coeff = coefficients.pop(sub_key, None)
            if cur_sub_coeff:
                constant = constant - cur_sub_coeff * sub_const
                for k, v in sub_coefficients.items():
                    updated = coefficients.get(k, 0) - cur_sub_coeff * v
                    if updated == 0:
                        coefficients.pop(k, None)
                    else:
                        coefficients[k] = updated

            if coefficients:
                new_equations.append((coefficients, constant))

        equations = new_equations

    raise ValueError(f"Target {target!r} not found")


@timer
def get_answer_2(data: list[str], target: str) -> tuple[int, int]:
    x_equations, y_equations = parse_equations(data)
    x = solve_equations(x_equations, target)
    y = solve_equations(y_equations, target)
    return x, y


def solve_equations_z3(equations: list[tuple[dict, int]], target: str) -> int:
    z3_vars = {}
    for coefficients, _ in equations:
        for name in coefficients:
            if name not in z3_vars:
                z3_vars[name] = Real(name)

    solver = Solver()
    for coefficients, constant in equations:
        left = Sum(z3_vars[k] * v for k, v in coefficients.items())
        constraint = left == constant
        solver.add(constraint)

    if solver.check() == sat:
        m = solver.model()
        return int(m[z3_vars[target]].as_fraction())
    raise ValueError("There are no solutions")


@timer
def get_answer_2_z3(data: list[str], target: str) -> tuple[int, int]:
    x_equations, y_equations = parse_equations(data)
    x = solve_equations_z3(x_equations, target)
    y = solve_equations_z3(y_equations, target)
    return x, y


def main():
    file = "input.txt"
    data = get_data(file)
    descriptions = {desc.split(" ", 1)[0]: desc for desc in data}

    start = "SHOVEL"
    start_location = get_answer(descriptions, start)
    print(f"{start}={start_location.x},{start_location.y}")

    x, y = get_answer_2(data, start)
    print(f"{start}={x},{y}")
    target = "X"
    x, y = get_answer_2(data, target)
    print(f"{target}={x},{y}")

    x, y = get_answer_2_z3(data, target)
    print(f"{target}={x},{y}")


if __name__ == "__main__":
    main()
