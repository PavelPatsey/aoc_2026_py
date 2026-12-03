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


def get_square_vertices(points, grid) -> tuple | None:
    (r0, c0), (r1, c1) = points
    if (r0, c0) == (r1, c1):
        return None

    dr = r1 - r0
    dc = c1 - c0

    r2, c2 = r1 - dc, c1 + dr
    r3, c3 = r0 - dc, c0 + dr

    vertices = [(r0, c0), (r1, c1), (r2, c2), (r3, c3)]
    if all(in_grid(r, c, grid) and grid[r][c] == "#" for r, c in vertices):
        return tuple(sorted(vertices))
    return None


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
            vertices = get_square_vertices(square, grid)
            if vertices:
                squares.add(vertices)
    print(f"{squares=}")
    res = len(squares)
    return res


def main():
    file = "input.txt"
    grid = get_data(file)
    print(grid)
    print(f"{get_answer(grid)=}")
    print(f"{get_answer_2(grid)=}")


if __name__ == "__main__":
    g = ["#...#", ".....", ".....", ".....", "#...#"]
    assert get_answer(g) == 1
    assert get_answer_2(g) == 1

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

    g = ["..#..", ".....", "#...#", ".....", "..#.."]
    assert get_answer_2(g) == 1

    g = ["#..#..#", ".......", ".......", "#..#..#", ".......", ".......", "#..#..#"]
    assert get_answer_2(g) == 6

    g = ['#######', '#######', '#######', '#######', '#######', '#######', '#######']
    assert get_answer_2(g) == 196

    main()
