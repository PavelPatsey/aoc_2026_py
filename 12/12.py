import heapq
import re
from collections import deque
from itertools import combinations_with_replacement

from utils import timer

DIRS4 = (
    (0, -1),
    (0, 1),
    (-1, 0),
    (1, 0),
)


LEFT = (0, -1)
RIGHT = (0, 1)
UP = (-1, 0)
DOWN = (1, 0)


def parse_rooms(input_file: str) -> tuple[dict, dict]:
    with open(input_file, "r") as file:
        data = file.read().strip().split("\n\n\n")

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


def find_weights_mundane(grid) -> dict:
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


def assert_side_midpoint_node(
    node: tuple[int, int],
    side: tuple[int, int],
    grid,
) -> None:
    """
    This function checks (confirms) the assumption that the cells are connected at the midpoints of their sides.
    """
    rows = len(grid)
    cols = len(grid[0])

    r, c = node
    if side == LEFT:
        assert r == rows // 2
        assert c == 0
    elif side == RIGHT:
        assert r == rows // 2
        assert c == cols - 1
    elif side == UP:
        assert r == 0
        assert c == cols // 2
    elif side == DOWN:
        assert r == rows - 1
        assert c == cols // 2
    else:
        raise ValueError(f"Unknown or invalid side: {side}")


def side_to_edge(
    side: tuple[int, int],
    grid,
) -> list[tuple[tuple[int, int], tuple[int, int]]]:
    rows = len(grid)
    cols = len(grid[0])
    if side == LEFT:
        return [((r, 0), LEFT) for r in range(rows)]
    elif side == RIGHT:
        return [((r, cols - 1), RIGHT) for r in range(rows)]
    elif side == UP:
        return [((0, c), UP) for c in range(cols)]
    elif side == DOWN:
        return [((rows - 1, c), DOWN) for c in range(cols)]
    else:
        raise AssertionError(f"Wrong direction: {side}")


def dijkstra(
    src_side: tuple[int, int],
    dst_side: tuple[int, int],
    grid,
    weights,
) -> int | None:
    if src_side == dst_side:
        return 0

    starts = side_to_edge(src_side, grid)
    ends = side_to_edge(dst_side, grid)

    queue = []
    distances = {}
    for start_node, start_side in starts:
        start_r, start_c = start_node
        start_node_name = grid[start_r][start_c]
        start_dist = weights[start_node_name][start_side, start_side]
        distances[start_node, start_side, start_node, start_side] = start_dist
        state = start_dist, start_node, start_side, start_node, start_side
        queue.append(state)
    heapq.heapify(queue)

    while queue:
        state = heapq.heappop(queue)
        dist, node, side, start_node, start_side = state

        if dist > distances.get((node, side, start_node, start_side), float("inf")):
            continue

        if (node, side) in ends:
            assert_side_midpoint_node(node, side, grid)
            assert_side_midpoint_node(start_node, start_side, grid)
            return dist

        r, c = node
        node_name = grid[r][c]

        # go to the next node
        dr, dc = side
        new_node = nr, nc = r + dr, c + dc
        new_side = dr * (-1), dc * (-1)
        new_dist = dist + 1
        key = start_node, start_side, new_node, new_side
        if in_grid(nr, nc, grid) and new_dist < distances.get(key, float("inf")):
            distances[key] = new_dist
            new_state = new_dist, new_node, new_side, start_node, start_side
            heapq.heappush(queue, new_state)

        # go to the remaining sides of the node
        for new_side in (x for x in DIRS4 if x != side):
            d_dist = weights[node_name][side, new_side]
            if d_dist is not None:
                new_dist = dist + d_dist
                key = start_node, start_side, node, new_side
                if new_dist < distances.get(key, float("inf")):
                    distances[key] = new_dist
                    new_state = new_dist, node, new_side, start_node, start_side
                    heapq.heappush(queue, new_state)

    return None


def find_distances(grid, weights) -> dict:
    distances = {}
    for src_dir, dst_dir in combinations_with_replacement(DIRS4, 2):
        dist = dijkstra(src_dir, dst_dir, grid, weights)
        distances[src_dir, dst_dir] = dist
        distances[dst_dir, src_dir] = dist
    return distances


@timer
def main():
    file = "input.txt"
    recursive_rooms, mundane_rooms = parse_rooms(file)
    weights = {}
    for name, room in mundane_rooms.items():
        weights[name] = find_weights_mundane(room)
    print(f"mundane state: {weights['T'][LEFT, RIGHT] = }")

    recursive_expansions = 9
    for i in range(recursive_expansions):
        new_weights = {}
        for name, room in recursive_rooms.items():
            distances = find_distances(room, weights)
            new_weights[name] = distances

        weights = new_weights
        print(f"recursive expansions={i}: {weights['T'][LEFT, RIGHT] = }")


def test_dijkstra_room_T():
    weights = {
        "T": {
            ((0, -1), (0, -1)): 0,
            ((0, -1), (0, 1)): 6,
            ((0, 1), (0, -1)): 6,
            ((0, -1), (-1, 0)): 8,
            ((-1, 0), (0, -1)): 8,
            ((0, -1), (1, 0)): 4,
            ((1, 0), (0, -1)): 4,
            ((0, 1), (0, 1)): 0,
            ((0, 1), (-1, 0)): 4,
            ((-1, 0), (0, 1)): 4,
            ((0, 1), (1, 0)): 4,
            ((1, 0), (0, 1)): 4,
            ((-1, 0), (-1, 0)): 0,
            ((-1, 0), (1, 0)): 6,
            ((1, 0), (-1, 0)): 6,
            ((1, 0), (1, 0)): 0,
        },
        "t": {
            ((0, -1), (0, -1)): 0,
            ((0, -1), (0, 1)): None,
            ((0, 1), (0, -1)): None,
            ((0, -1), (-1, 0)): None,
            ((-1, 0), (0, -1)): None,
            ((0, -1), (1, 0)): 4,
            ((1, 0), (0, -1)): 4,
            ((0, 1), (0, 1)): 0,
            ((0, 1), (-1, 0)): 4,
            ((-1, 0), (0, 1)): 4,
            ((0, 1), (1, 0)): None,
            ((1, 0), (0, 1)): None,
            ((-1, 0), (-1, 0)): 0,
            ((-1, 0), (1, 0)): None,
            ((1, 0), (-1, 0)): None,
            ((1, 0), (1, 0)): 0,
        },
        "9": {
            ((0, -1), (0, -1)): 0,
            ((0, -1), (0, 1)): None,
            ((0, 1), (0, -1)): None,
            ((0, -1), (-1, 0)): None,
            ((-1, 0), (0, -1)): None,
            ((0, -1), (1, 0)): None,
            ((1, 0), (0, -1)): None,
            ((0, 1), (0, 1)): 0,
            ((0, 1), (-1, 0)): None,
            ((-1, 0), (0, 1)): None,
            ((0, 1), (1, 0)): None,
            ((1, 0), (0, 1)): None,
            ((-1, 0), (-1, 0)): 0,
            ((-1, 0), (1, 0)): None,
            ((1, 0), (-1, 0)): None,
            ((1, 0), (1, 0)): 0,
        },
        "2": {
            ((0, -1), (0, -1)): 0,
            ((0, -1), (0, 1)): None,
            ((0, 1), (0, -1)): None,
            ((0, -1), (-1, 0)): 4,
            ((-1, 0), (0, -1)): 4,
            ((0, -1), (1, 0)): None,
            ((1, 0), (0, -1)): None,
            ((0, 1), (0, 1)): 0,
            ((0, 1), (-1, 0)): None,
            ((-1, 0), (0, 1)): None,
            ((0, 1), (1, 0)): 4,
            ((1, 0), (0, 1)): 4,
            ((-1, 0), (-1, 0)): 0,
            ((-1, 0), (1, 0)): None,
            ((1, 0), (-1, 0)): None,
            ((1, 0), (1, 0)): 0,
        },
    }

    grid = [
        ["9", "2", "t", "t", "9"],
        ["2", "9", "2", "9", "t"],
        ["T", "T", "t", "2", "T"],
        ["t", "t", "t", "2", "9"],
        ["9", "9", "t", "9", "t"],
    ]
    assert dijkstra(LEFT, RIGHT, grid, weights) == 40
    assert dijkstra(RIGHT, LEFT, grid, weights) == 40

    assert dijkstra(LEFT, UP, grid, weights) is None
    assert dijkstra(RIGHT, UP, grid, weights) is None
    assert dijkstra(RIGHT, DOWN, grid, weights) is None


def test_weights_T():
    grid = [
        ["#", "#", ".", "#", "#"],
        ["#", "#", ".", ".", "#"],
        [".", ".", "#", ".", "."],
        ["#", ".", ".", ".", "#"],
        ["#", "#", ".", "#", "#"],
    ]
    weights = find_weights_mundane(grid)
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
    weights = find_weights_mundane(grid)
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
    weights = find_weights_mundane(grid)
    assert weights[UP, UP] == 0
    assert weights[UP, RIGHT] is None
    assert weights[UP, DOWN] is None
    assert weights[UP, LEFT] == 4


if __name__ == "__main__":
    test_weights_T()
    test_weights_9()
    test_weights_2()
    test_dijkstra_room_T()
    main()
