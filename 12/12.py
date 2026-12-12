import re
from collections import deque
from itertools import combinations_with_replacement

DIRS4 = (
    (0, -1),
    (0, 1),
    (-1, 0),
    (1, 0),
)

DIRS4_DICT = {
    "UP": (-1, 0),
    "DOWN": (1, 0),
    "LEFT": (0, -1),
    "RIGHT": (0, 1),
}


LEFT = (0, -1)
RIGHT = (0, 1)
UP = (-1, 0)
DOWN = (1, 0)


def parse_rooms(input_file: str) -> tuple[dict, dict]:
    with open(input_file, "r") as file:
        data = file.read().strip().split("\n\n\n")
    print(data)

    recursive_rooms = {}
    mundane_rooms = {}
    for room in data:
        name_str, recursive_str, mundane_str = room.strip().split("\n\n")

        match = re.search(r'Room "([A-Za-z0-9]+)":', name_str)
        assert match is not None
        name = match.group(1)

        recursive = [[x for x in line] for line in recursive_str.strip().splitlines()]
        recursive_rooms[name] = recursive
        mundane = [[x for x in line] for line in mundane_str.strip().splitlines()]
        mundane_rooms[name] = mundane

    return recursive_rooms, mundane_rooms


def in_grid(r, c, grid):
    rows = len(grid)
    cols = len(grid[0])
    return 0 <= r < rows and 0 <= c < cols


def find_shortest_length_path_bfs(
    src: tuple[int, int], dst: tuple[int, int], grid
) -> int | None:
    visited = set()
    visited.add(src)
    queue = deque([(0, src)])

    while queue:
        n, node = queue.popleft()
        if node == dst:
            return n
        r, c = node
        for dr, dc in DIRS4:
            nr = r + dr
            nc = c + dc
            next_node = nr, nc
            if (
                in_grid(nr, nc, grid)
                and grid[nr][nc] != "#"
                and next_node not in visited
            ):
                visited.add(next_node)
                queue.append((n + 1, next_node))

    return None


def find_weights(grid) -> dict:
    rows = len(grid)
    cols = len(grid[0])

    dir_to_node = {
        LEFT: (rows // 2, 0),
        RIGHT: (rows // 2, cols - 1),
        UP: (0, cols // 2),
        DOWN: (rows - 1, cols // 2),
    }

    weights = {}
    for src_dir, dst_dir in combinations_with_replacement(DIRS4, 2):
        src_node = dir_to_node[src_dir]
        dst_node = dir_to_node[dst_dir]
        assert grid[src_node[0]][src_node[1]] == "."
        assert grid[dst_node[0]][dst_node[1]] == "."
        weight = find_shortest_length_path_bfs(src_node, dst_node, grid)
        weights[src_dir, dst_dir] = weight
        weights[dst_dir, src_dir] = weight
    return weights


def main():
    file = "test_input.txt"
    recursive_rooms, mundane_rooms = parse_rooms(file)
    print(f'{mundane_rooms["2"]=}')


def test_weights_T():
    grid = [
        ["#", "#", ".", "#", "#"],
        ["#", "#", ".", ".", "#"],
        [".", ".", "#", ".", "."],
        ["#", ".", ".", ".", "#"],
        ["#", "#", ".", "#", "#"],
    ]
    weights = find_weights(grid)
    assert weights[UP, UP] == 0
    assert weights[UP, RIGHT] == 4
    assert weights[UP, DOWN] == 6
    assert weights[UP, LEFT] == 8

    assert weights[RIGHT, RIGHT] == 0
    assert weights[RIGHT, DOWN] == 4
    assert weights[RIGHT, LEFT] == 6
    assert weights[RIGHT, UP] == 4


def test_weights_9():
    grid = [
        ["#", "#", ".", "#", "#"],
        ["#", "#", "#", ".", "#"],
        [".", ".", "#", ".", "."],
        ["#", ".", "#", "#", "#"],
        ["#", "#", ".", "#", "#"],
    ]
    weights = find_weights(grid)
    assert weights[UP, UP] == 0
    assert weights[UP, RIGHT] is None
    assert weights[UP, DOWN] is None
    assert weights[UP, LEFT] is None

    assert weights[LEFT, UP] is None
    assert weights[LEFT, RIGHT] is None
    assert weights[LEFT, DOWN] is None
    assert weights[LEFT, LEFT] == 0


def test_weights_2():
    grid = [
        ["#", "#", ".", "#", "#"],
        ["#", ".", ".", "#", "#"],
        [".", ".", "#", ".", "."],
        ["#", "#", ".", ".", "#"],
        ["#", "#", ".", "#", "#"],
    ]
    weights = find_weights(grid)
    assert weights[UP, UP] == 0
    assert weights[UP, RIGHT] is None
    assert weights[UP, DOWN] is None
    assert weights[UP, LEFT] == 4


if __name__ == "__main__":
    test_weights_T()
    test_weights_9()
    test_weights_2()
    main()
