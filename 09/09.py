from copy import deepcopy

DIRS4 = (
    (0, -1),
    (0, 1),
    (-1, 0),
    (1, 0),
)

TRACE_TO_MICROSECONDS = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def get_data(input_file: str):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    return data


def get_grid(data) -> list[list[str]]:
    return [[x for x in row] for row in data]


def show_grid(grid):
    rows = len(grid)
    for r in range(rows):
        print("".join(grid[r]))
    print()


def in_grid(r, c, grid):
    rows = len(grid)
    cols = len(grid[0])
    return 0 <= r < rows and 0 <= c < cols


DIRS4_DICT = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1),
}

SHAPE_TO_DIRS = {
    "|": {"up", "down"},
    "-": {"left", "right"},
    "F": {"right", "down"},
    "7": {"left", "down"},
    "L": {"up", "right"},
    "J": {"left", "up"},
}


def find_trace(r, c, grid) -> str | None:
    state = {}

    # up (-1, 0)
    dr, dc = DIRS4_DICT["up"]
    if not in_grid(r + dr, c + dc, grid):
        state["up"] = False
    elif grid[r + dr][c + dc] == ".":
        state["up"] = None
    elif grid[r + dr][c + dc] in {"F", "7", "|"}:
        state["up"] = True
    else:
        state["up"] = False

    # right (0, 1)
    dr, dc = DIRS4_DICT["right"]
    if not in_grid(r + dr, c + dc, grid):
        state["right"] = False
    elif grid[r + dr][c + dc] == ".":
        state["right"] = None
    elif grid[r + dr][c + dc] in {"J", "7", "-"}:
        state["right"] = True
    else:
        state["right"] = False

    # down (1, 0)
    dr, dc = DIRS4_DICT["down"]
    if not in_grid(r + dr, c + dc, grid):
        state["down"] = False
    elif grid[r + dr][c + dc] == ".":
        state["down"] = None
    elif grid[r + dr][c + dc] in {"L", "J", "|"}:
        state["down"] = True
    else:
        state["down"] = False

    # left (0, -1)
    dr, dc = DIRS4_DICT["left"]
    if not in_grid(r + dr, c + dc, grid):
        state["left"] = False
    elif grid[r + dr][c + dc] == ".":
        state["left"] = None
    elif grid[r + dr][c + dc] in {"L", "F", "-"}:
        state["left"] = True
    else:
        state["left"] = False

    must_connect = {k for k, v in state.items() if v is True}
    if len(must_connect) > 2:
        return None
    cannot_connect = {k for k, v in state.items() if v is False}
    if len(cannot_connect) > 2:
        return None

    # state = {"up": False, "right": False, "down": None, "left": None}
    # must_connect = set()
    # cannot_connect = {"right", "up"}

    candidates = []
    for shape, dirs in SHAPE_TO_DIRS.items():
        if must_connect.issubset(dirs) and dirs.isdisjoint(cannot_connect):
            candidates.append(shape)

    if len(candidates) == 1:
        return candidates[0]

    return None


def resolve_grid(input_grid) -> list[list[str]]:
    grid = deepcopy(input_grid)
    rows = len(grid)
    cols = len(grid[0])

    found = True
    while found:
        found = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == ".":
                    trace = find_trace(r, c, grid)
                    if trace:
                        grid[r][c] = trace
                        found = True

    return grid


def calculate_grid(grid: list[list[str]]) -> int:
    res = 0
    rows = len(grid)
    cols = len(grid[0])

    for r in range(rows):
        for c in range(cols):
            trace = grid[r][c]
            ms = TRACE_TO_MICROSECONDS.get(trace, 0)
            dx = ms * (1 + r + c * 1000)
            res += dx
    return res


def get_answer(grid):
    resolved_grid = resolve_grid(grid)
    res = calculate_grid(resolved_grid)
    return res


def main():
    file = "test_input_2.txt"
    data = get_data(file)
    grid = get_grid(data)
    print(get_answer(grid))


def tests_find_cell():
    grid = [
        [".", ".", ".", "#", ".", "."],
        [".", ".", ".", ".", ".", "."],
        ["F", ".", ".", ".", "F", "."],
        ["L", ".", ".", "7", ".", "."],
        [".", ".", ".", ".", ".", "."],
        [".", ".", ".", "#", ".", "."],
    ]
    assert find_trace(0, 2, grid) == "7"
    assert find_trace(0, 0, grid) == "F"
    assert find_trace(5, 0, grid) == "L"
    assert find_trace(5, 5, grid) == "J"
    assert find_trace(0, 5, grid) == "7"
    assert find_trace(1, 1, grid) is None

    grid = [
        ["F", ".", "7", "#", ".", "."],
        [".", ".", ".", ".", ".", "."],
        ["F", ".", "J", ".", "F", "."],
        ["L", ".", ".", "7", ".", "."],
        [".", ".", ".", ".", ".", "."],
        [".", ".", ".", "#", ".", "."],
    ]
    assert find_trace(0, 1, grid) == "-"
    assert find_trace(1, 2, grid) == "|"
    assert find_trace(4, 4, grid) is None


def test_resolve_grid():
    grid = [
        [".", ".", ".", "#", ".", "."],
        [".", ".", ".", ".", ".", "."],
        ["F", ".", ".", ".", "F", "."],
        ["L", ".", ".", "7", ".", "."],
        [".", ".", ".", ".", ".", "."],
        [".", ".", ".", "#", ".", "."],
    ]
    expected_new_grid = [
        ["F", "-", "7", "#", "F", "7"],
        ["L", ".", ".", ".", ".", "."],
        ["F", ".", ".", "J", "F", "."],
        ["L", ".", ".", "7", ".", "."],
        ["F", ".", ".", ".", ".", "."],
        ["L", "-", "J", "#", "L", "J"],
    ]
    actual_new_grid = resolve_grid(grid)
    assert actual_new_grid == expected_new_grid

    grid = [
        [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
        [".", "|", ".", "F", ".", ".", "|", ".", ".", "."],
        [".", ".", "|", ".", ".", ".", ".", "-", ".", "."],
        [".", ".", ".", "L", ".", "F", "-", ".", ".", "J"],
        ["L", ".", ".", ".", "#", ".", ".", ".", "-", "."],
        [".", ".", ".", ".", ".", "-", ".", ".", ".", "|"],
        [".", ".", "7", "#", "L", ".", ".", "|", ".", "."],
        ["|", ".", ".", ".", ".", ".", ".", ".", ".", "."],
        [".", ".", "|", "|", ".", ".", "-", ".", "-", "."],
        [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    ]
    expected_new_grid = [
        ["F", "7", "F", "-", ".", ".", ".", ".", ".", "7"],
        ["|", "|", "|", "F", ".", ".", "|", "L", ".", "."],
        [".", ".", "|", "|", "F", "J", "L", "-", ".", "."],
        [".", ".", ".", "L", "J", "F", "-", ".", ".", "J"],
        ["L", ".", ".", "7", "#", "L", ".", ".", "-", "7"],
        ["F", ".", ".", "J", "F", "-", ".", "F", "7", "|"],
        ["|", "F", "7", "#", "L", ".", ".", "|", "|", "|"],
        ["|", "|", "|", "F", ".", ".", ".", "J", "L", "J"],
        ["|", "|", "|", "|", ".", ".", "-", "-", "-", "7"],
        ["L", "J", "L", "J", "L", "-", "-", "-", "-", "J"],
    ]
    actual_new_grid = resolve_grid(grid)
    assert actual_new_grid == expected_new_grid


def test_calculate_grid():
    grid = [
        ["F", "-", "7"],
        ["|", "#", "|"],
        ["L", "-", "J"],
    ]
    assert calculate_grid(grid) == 50104

    grid = [
        ["F", "7", "F", "-", ".", ".", ".", ".", ".", "7"],
        ["|", "|", "|", "F", ".", ".", "|", "L", ".", "."],
        [".", ".", "|", "|", "F", "J", "L", "-", ".", "."],
        [".", ".", ".", "L", "J", "F", "-", ".", ".", "J"],
        ["L", ".", ".", "7", "#", "L", ".", ".", "-", "7"],
        ["F", ".", ".", "J", "F", "-", ".", "F", "7", "|"],
        ["|", "F", "7", "#", "L", ".", ".", "|", "|", "|"],
        ["|", "|", "|", "F", ".", ".", ".", "J", "L", "J"],
        ["|", "|", "|", "|", ".", ".", "-", "-", "-", "7"],
        ["L", "J", "L", "J", "L", "-", "-", "-", "-", "J"],
    ]
    assert calculate_grid(grid) == 1853455


def run_tests():
    tests_find_cell()
    test_resolve_grid()
    test_calculate_grid()


if __name__ == "__main__":
    run_tests()
    main()
