from collections import defaultdict
from copy import deepcopy

DIRS4 = (
    (0, -1),
    (0, 1),
    (-1, 0),
    (1, 0),
)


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


def find_cell(r, c, grid) -> str | None:
    if not in_grid(r, c, grid):
        return None

    # "-" left (0, -1) and right (0, 1)
    if (
        in_grid(r, c - 1, grid)
        and grid[r][c - 1] in {"L", "F", "-"}
        and in_grid(r, c + 1, grid)
        and grid[r][c + 1] in {"J", "7", "-"}
    ):
        return "-"

    # "|" up (-1, 0) and down (1, 0)
    if (
        in_grid(r - 1, c, grid)
        and grid[r - 1][c] in {"F", "7", "|"}
        and in_grid(r + 1, c, grid)
        and grid[r + 1][c] in {"L", "J", "|"}
    ):
        return "|"

    code = []
    # up (-1, 0)
    if in_grid(r - 1, c, grid) and grid[r - 1][c] in {"F", "7", "|", "."}:
        code.append(1)
    else:
        code.append(0)
    # right (0, 1)
    if in_grid(r, c + 1, grid) and grid[r][c + 1] in {"J", "7", "-", "."}:
        code.append(1)
    else:
        code.append(0)
    # down (1, 0)
    if in_grid(r + 1, c, grid) and grid[r + 1][c] in {"L", "J", "|", "."}:
        code.append(1)
    else:
        code.append(0)
    # left (0, -1)
    if in_grid(r, c - 1, grid) and grid[r][c - 1] in {"L", "F", "-", "."}:
        code.append(1)
    else:
        code.append(0)

    code_str = "".join(str(x) for x in code)

    code_to_cell = {
        # urdl
        "1100": "L",
        "0110": "F",
        "0011": "7",
        "1001": "J",
    }

    cell = code_to_cell.get(code_str, None)

    return cell


def calculate_grid(input_grid) -> list[list[str]]:
    grid = deepcopy(input_grid)
    rows = len(grid)
    cols = len(grid[0])

    # grid[0][0] = "F"
    # grid[0][cols - 1] = "7"
    # grid[rows - 1][0] = "L"
    # grid[rows - 1][cols - 1] = "J"

    found = True
    while found:
        found = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == ".":
                    for dr, dc in DIRS4:
                        nr = r + dr
                        nc = c + dc
                        cell = find_cell(nr, nc, grid)
                        if cell:
                            grid[nr][nc] = cell
                            found = True
        show_grid(grid)
    return grid


def get_answer(grid):
    new_grid = calculate_grid(grid)
    return


def main():
    file = "test_input.txt"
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
    assert find_cell(0, 2, grid) == "7"
    assert find_cell(0, 0, grid) == "F"
    assert find_cell(5, 0, grid) == "L"
    assert find_cell(5, 5, grid) == "J"
    assert find_cell(0, 5, grid) == "7"
    assert find_cell(1, 1, grid) is None

    grid = [
        ["F", ".", "7", "#", ".", "."],
        [".", ".", ".", ".", ".", "."],
        ["F", ".", "J", ".", "F", "."],
        ["L", ".", ".", "7", ".", "."],
        [".", ".", ".", ".", ".", "."],
        [".", ".", ".", "#", ".", "."],
    ]
    assert find_cell(0, 1, grid) == "-"
    assert find_cell(1, 2, grid) == "|"
    assert find_cell(4, 4, grid) is None


def test_calculate_grid():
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
    actual_new_grid = calculate_grid(grid)
    assert actual_new_grid == expected_new_grid


def run_tests():
    tests_find_cell()
    test_calculate_grid()


if __name__ == "__main__":
    run_tests()
    main()
