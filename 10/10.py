from collections import deque
from textwrap import dedent

from utils import timer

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


@timer
def bfs(start, grid) -> int:
    visited = set()
    visited.add(start)
    queue = deque([(0, start)])

    while queue:
        n, (r, c) = queue.popleft()
        if grid[r][c] == "S":
            print(f"{n=}")
            return n

        for dr, dc in DIRS4:
            nr = r + dr
            nc = c + dc
            new_pos = (nr, nc)
            if grid[nr][nc] != "#" and new_pos not in visited:
                visited.add(new_pos)
                state = n + 1, new_pos
                queue.append(state)

    raise AssertionError("No result")


def get_robots_shelters(grid):
    robots = []
    shelters = []
    rows = len(grid)
    cols = len(grid[0])
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "@":
                robots.append((r, c))
            if grid[r][c] == "S":
                shelters.append((r, c))

    shelters = tuple(sorted(shelters))
    robots = tuple(sorted(robots))
    return robots, shelters


def get_answer(grids):
    res = 1
    for grid in grids:
        robots, _shelters = get_robots_shelters(grid)
        res *= sum(bfs(robot, grid) for robot in robots)
    return res


# It might be needed in the second part
@timer
def min_instructions(grid) -> int:
    robots = []
    shelters = []
    rows = len(grid)
    cols = len(grid[0])
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "@":
                robots.append((r, c))
            if grid[r][c] == "S":
                shelters.append((r, c))

    shelters = tuple(sorted(shelters))
    robots = tuple(sorted(robots))
    visited = set()
    visited.add(robots)
    queue = deque([(0, robots)])

    while queue:
        n, robots = queue.popleft()

        if robots == shelters:
            print(f"{n=}")
            return n

        for i, pos in enumerate(robots):
            r, c = pos

            if grid[r][c] == "S":
                continue

            for dr, dc in DIRS4:
                nr = r + dr
                nc = c + dc
                new_pos = nr, nc

                if grid[nr][nc] != "#" and new_pos not in robots:
                    new_robots = list(robots)
                    new_robots[i] = nr, nc
                    new_robots = tuple(sorted(new_robots))
                    if new_robots not in visited:
                        visited.add(new_robots)
                        state = n + 1, new_robots
                        queue.append(state)

    raise AssertionError("No result")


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
    assert bfs((1, 1), grid) == 8
    assert bfs((1, 7), grid) == 8
    assert bfs((1, 13), grid) == 12


if __name__ == "__main__":
    test()
    main()
