from collections import deque
from textwrap import dedent

DIRS4 = (
    (0, -1),
    (0, 1),
    (-1, 0),
    (1, 0),
)


def get_data(input_file: str):
    with open(input_file, "r") as file:
        file_data = file.read().strip()
    return file_data


def get_grids(file_data):
    grids = []
    for data in file_data.split("\n\n"):
        grid = [[x for x in line] for line in data.splitlines()]
        grids.append(grid)

    return grids


def show_grid(grid):
    rows = len(grid)
    for r in range(rows):
        print("".join(grid[r]))
    print()


def bfs(grid):
    coordinates = []
    shelters = []
    rows = len(grid)
    cols = len(grid[0])
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "@":
                coordinates.append((r, c))
            if grid[r][c] == "S":
                shelters.append((r, c))

    results = []
    shelters = tuple(sorted(shelters))
    coordinates = tuple(sorted(coordinates))
    visited = set()
    visited.add(coordinates)
    queue = deque([(0, coordinates)])

    while queue:
        n, robots = queue.popleft()

        if robots == shelters:
            results.append(n)

        for i, pos in enumerate(robots):
            r, c = pos
            for dr, dc in DIRS4:
                nr = r + dr
                nc = c + dc
                new_pos = nr, nc

                if grid[nr][nc] != "#" and new_pos not in robots:
                    new_pos = nr, nc
                    new_positions = robots[:i] + (new_pos,) + robots[i + 1 :]
                    new_positions = tuple(sorted(new_positions))
                    if new_positions not in visited:
                        visited.add(new_positions)
                        state = n + 1, new_positions
                        queue.append(state)
    print(f"{results=}")
    return min(results)


def get_answer(grids):
    res = 1
    for grid in grids:
        res *= bfs(grid)
    return res


def main():
    file = "test_input.txt"
    data = get_data(file)
    grids = get_grids(data)
    # for grid in grids:
    #     show_grid(grid)
    print(get_answer(grids))


def test():
    data = dedent("""
        ###################
        #@#...#@....#@....#
        #.#.#.#.###.#.#####
        #...#.#.#.#.#.#...#
        #.#####.#.#.#.#.#.#
        #....S#...#S#...#S#
        ###################
        """).strip()
    grid = get_grids(data)[0]
    bfs(grid)


if __name__ == "__main__":
    test()
    main()
