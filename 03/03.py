from itertools import combinations, product


def get_data(input_file):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    return data


def in_grid(r, c, grid) -> bool:
    rows = len(grid)
    cols = len(grid[0])
    return 0 <= r < rows and 0 <= c < cols


def points_in_grid(r0, r1, c0, c1, grid) -> bool:
    return (
        in_grid(r0, c0, grid)
        and in_grid(r1, c0, grid)
        and in_grid(r0, c1, grid)
        and in_grid(r1, c1, grid)
    )


def is_square(r0, r1, c0, c1, grid) -> bool:
    return grid[r0][c0] == grid[r0][c1] == grid[r1][c0] == grid[r1][c1] == "#"


def is_valid_square(points, grid) -> bool:
    (r0, c0), (r1, c1) = points
    if (r0, c0) == (r1, c1):
        return False

    dr = r1 - r0
    dc = c1 - c0

    r2, c2 = r1 - dc, c1 + dr
    r3, c3 = r0 - dc, c0 + dr

    return (
        in_grid(r0, c0, grid)
        and grid[r0][c0] == "#"
        and in_grid(r1, c1, grid)
        and grid[r1][c1] == "#"
        and in_grid(r2, c2, grid)
        and grid[r2][c2] == "#"
        and in_grid(r3, c3, grid)
        and grid[r3][c3] == "#"
    )


def get_answer(grid):
    squares = set()
    rows = len(grid)
    cols = len(grid[0])
    for r in range(rows):
        s = []
        for c in range(cols):
            if grid[r][c] == "#":
                s.append(c)

        for comb in combinations(s, 2):
            c0, c1 = comb
            dr = c1 - c0
            r0 = r
            r1 = r + dr
            if points_in_grid(r0, r1, c0, c1, grid) and is_square(r0, r1, c0, c1, grid):
                t = (r0, c0), (r1, c1)
                squares.add(t)

    res = len(squares)
    return res


def get_answer_2(grid):
    squares = set()
    visited = set()
    rows = len(grid)
    cols = len(grid[0])
    for row0, col0 in product(range(rows), range(cols)):
        for row1, col1 in product(range(rows), range(cols)):
            t = (row0, col0), (row1, col1)
            square = tuple(sorted(t))
            if square in visited:
                continue
            visited.add(square)
            (r0, c0), (r1, c1) = square
            if is_valid_square(square, grid):
                squares.add(square)
    print(f'{squares=}')
    res = len(squares)//2
    return res


def main():
    file = "test_input.txt"
    grid = get_data(file)
    print(grid)
    print(f"{get_answer(grid)=}")
    print(f"{get_answer_2(grid)=}")


if __name__ == "__main__":
    g = ["#...#", ".....", ".....", ".....", "#...#"]
    assert get_answer(g) == 1

    g = [".#..#", ".....", ".....", ".#..#", "....."]
    assert get_answer(g) == 1

    g = [".....", ".....", ".##..", ".##..", "....."]
    assert get_answer(g) == 1

    g = ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]
    assert get_answer(g) == 1

    g = ["#..#", ".##.", ".##.", "#..#"]
    assert get_answer(g) == 2

    g = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]
    assert get_answer(g) == 5

    g = ["#...#", ".....", ".....", ".....", "#...#"]
    assert get_answer_2(g) == 1

    main()
