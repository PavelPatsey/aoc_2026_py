from itertools import combinations, product


def get_data(input_file):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    return data


def in_grid(r, c, grid) -> bool:
    rows = len(grid)
    cols = len(grid[0])
    return 0 <= r < rows and 0 <= c < cols


def square_in_grid(r0, r1, c0, c1, grid) -> bool:
    return (
        in_grid(r0, c0, grid)
        and in_grid(r1, c0, grid)
        and in_grid(r0, c1, grid)
        and in_grid(r1, c1, grid)
    )


def is_valid_square(r0, r1, c0, c1, grid) -> bool:
    return grid[r0][c0] == grid[r0][c1] == grid[r1][c0] == grid[r1][c1] == "#"


def get_answer(grid):
    squares = set()
    rows = len(grid)
    cols = len(grid[0])
    for r in range(rows):
        s = []
        for c in range(cols):
            print(grid[r][c])
            if grid[r][c] == "#":
                s.append(c)

        print(f"{s=}")
        for comb in combinations(s, 2):
            print(f"{comb=}")
            c0, c1 = comb
            dx = c1 - c0
            r0 = r
            r1 = r + dx
            if square_in_grid(r0, r1, c0, c1, grid) and is_valid_square(
                r0, r1, c0, c1, grid
            ):
                t = (r0, c0), (r1, c1)
                squares.add(t)
                print(f"{squares=}")

    res = len(squares)
    return res


def main():
    file = "input.txt"
    grid = get_data(file)
    print(grid)
    print(f"{get_answer(grid)=}")


if __name__ == "__main__":
    grid = ["#...#", ".....", ".....", ".....", "#...#"]
    assert get_answer(grid) == 1

    grid = [".#..#", ".....", ".....", ".#..#", "....."]
    assert get_answer(grid) == 1

    grid = [".....", ".....", ".##..", ".##..", "....."]
    assert get_answer(grid) == 1

    grid = ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]
    assert get_answer(grid) == 1

    grid = ["#..#", ".##.", ".##.", "#..#"]
    assert get_answer(grid) == 2

    grid = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]
    assert get_answer(grid) == 5

    main()
