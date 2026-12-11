import heapq
from collections import deque
from functools import cache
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
        grid = tuple(tuple(x for x in line) for line in data.splitlines())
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
            new_pos = nr, nc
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


def make_distances_to_shelter(grid: tuple[tuple[str]]) -> dict[tuple[int, int], int]:
    distances = {}
    queue = deque()

    rows = len(grid)
    cols = len(grid[0])
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                pos = r, c
                distances[pos] = 0
                queue.append(pos)

    while queue:
        r, c = queue.popleft()
        for dr, dc in DIRS4:
            nr = r + dr
            nc = c + dc
            new_pos = (nr, nc)
            if grid[nr][nc] != "#" and new_pos not in distances:
                new_dist = distances[(r, c)] + 1
                distances[new_pos] = new_dist
                queue.append(new_pos)

    return distances


@timer
def a_star_broadcast(robots: tuple, shelters: tuple, grid: tuple[tuple[str]]) -> int:
    h_map = make_distances_to_shelter(grid)
    visited = {robots: 0}
    h0 = max(h_map[robot] for robot in robots)
    g0 = 0
    f0 = h0 + g0
    states = []
    state = f0, g0, robots
    states.append(state)
    heapq.heapify(states)

    while states:
        # f = g + h
        f, g, robots = heapq.heappop(states)

        if g > visited[robots]:
            continue

        if robots == shelters:
            return g

        for dr, dc in DIRS4:
            max_h = 0
            new_robots_list = list(robots)
            for i, pos in enumerate(robots):
                r, c = pos
                nr = r + dr
                nc = c + dc

                if grid[nr][nc] != "#":
                    h = h_map[(nr, nc)]
                    new_robots_list[i] = nr, nc
                else:
                    h = h_map[(r, c)]
                max_h = max(max_h, h)

            new_robots = tuple(new_robots_list)
            new_g = g + 1
            if new_robots not in visited or new_g < visited[new_robots]:
                visited[new_robots] = new_g
                new_f = new_g + max_h
                state = new_f, new_g, new_robots
                heapq.heappush(states, state)

    raise AssertionError("No result")


@timer
def get_answer_2(grids):
    res = 1
    for grid in grids:
        robots, shelters = get_robots_shelters(grid)
        res *= a_star_broadcast(robots, shelters, grid)
    return res


def main():
    file = "input.txt"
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


def test_a_star_broadcast():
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
    assert a_star_broadcast(robots, shelters, grid) == 21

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
    assert a_star_broadcast(robots, shelters, grid) == 16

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
    assert a_star_broadcast(robots, shelters, grid) == 34


if __name__ == "__main__":
    test_bfs()
    test_a_star_broadcast()
    main()
