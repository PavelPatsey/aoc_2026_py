import heapq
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


def bfs(start, grid) -> int:
    visited = set()
    visited.add(start)
    queue = deque([(0, start)])

    while queue:
        n, (r, c) = queue.popleft()

        if grid[r][c] == "S":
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


@timer
def get_answer(grids):
    res = 1
    for grid in grids:
        robots, _shelters = get_robots_shelters(grid)
        res *= sum(bfs(robot, grid) for robot in robots)
    return res


@timer
def min_instructions(robots: tuple, shelters: tuple, grid: list[list[str]]) -> int:
    visited = set()
    visited.add(robots)
    states = []
    state = 0, robots
    states.append(state)
    heapq.heapify(states)

    while states:
        n, robots = heapq.heappop(states)

        if robots == shelters:
            return n

        for dr, dc in DIRS4:
            new_robots_list = list(robots)
            for i, pos in enumerate(robots):
                r, c = pos
                nr = r + dr
                nc = c + dc

                if grid[nr][nc] != "#":
                    new_robots_list[i] = nr, nc

            new_robots = tuple(sorted(new_robots_list))
            if new_robots not in visited:
                visited.add(new_robots)
                state = n + 1, new_robots
                heapq.heappush(states, state)

    raise AssertionError("No result")


@timer
def get_answer_2(grids):
    res = 1
    for grid in grids:
        robots, shelters = get_robots_shelters(grid)
        res *= min_instructions(robots, shelters, grid)
    return res


def main():
    file = "test_input.txt"
    data = get_data(file)
    grids = get_grids(data)
    print(get_answer(grids))
    print(get_answer_2(grids))


def test_bfs():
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


def test_min_instructions():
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
    robots, shelters = get_robots_shelters(grid)
    assert min_instructions(robots, shelters, grid) == 21

    data = dedent("""
        #########################
        #@..#.#@....#@..#.#@....#
        #.###.#.#####.#.#.#####.#
        #.....#.#...#.#.#.#.#...#
        #####.#.#.###.###.#.#.###
        #....S#....S#....S#....S#
        #########################
        """).strip()

    grid = get_grids(data)[0]
    robots, shelters = get_robots_shelters(grid)
    assert min_instructions(robots, shelters, grid) == 16

    data = dedent("""
        #########################
        #@..#...#@....#.#@......#
        #.#.#.#.#.#####.#.#.#####
        #.#...#.#.#.....#.#.....#
        #.#######.#.###.#.#####.#
        #...#...#.#...#.#.#...#.#
        #.#.#.###.###.#.#.###.#.#
        #.#....S#.....#S#...#..S#
        #########################
        """).strip()

    grid = get_grids(data)[0]
    robots, shelters = get_robots_shelters(grid)
    assert min_instructions(robots, shelters, grid) == 34


if __name__ == "__main__":
    test_bfs()
    test_min_instructions()
    main()
