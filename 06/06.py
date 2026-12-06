from collections import defaultdict, deque

from utils import timer


def get_graph(input_file: str):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    graph = defaultdict(list)
    for x in data:
        a, b = x.strip().split("-")
        v = int(a)
        us = [int(x) for x in b.split(",")]
        for u in us:
            graph[v].append(u)
            graph[u].append(v)

    return graph


def bfs(start: int, graph: defaultdict[int, list[int]]) -> tuple[int, int]:
    visited = {start}
    queue = deque([[start]])
    res = 0

    while queue:
        res += 1
        curr_level = queue.popleft()
        next_level = []

        for node in curr_level:
            for neighbor in graph[node]:
                if neighbor not in visited:
                    next_level.append(neighbor)
                    visited.add(neighbor)

        if next_level:
            queue.append(next_level)

    return start, res


@timer
def get_answer(graph) -> int:
    mapped = map(lambda x: bfs(x, graph), graph)
    min_node, _min_res = min(mapped, key=lambda x: x[1])
    return min_node


def build_grid(graph: defaultdict[int, list[int]]) -> dict[int, tuple[int, int]]:
    corners = [node for node in graph if len(graph[node]) == 2]
    corner = corners[0]

    # first layer
    curr = graph[corner][0]
    row = [corner, curr]
    while len(graph[curr]) != 2:
        for neighbor in graph[curr]:
            if neighbor not in row and len(graph[neighbor]) <= 3:
                curr = neighbor
                row.append(curr)
                break

    # other layers
    grid = {node: (0, c) for c, node in enumerate(row)}
    size = len(row)
    prev_row = row
    for r in range(1, size):
        curr_row = []
        for c, above in enumerate(prev_row):
            for neighbor in graph[above]:
                if neighbor not in grid:
                    grid[neighbor] = (r, c)
                    curr_row.append(neighbor)
                    break
        prev_row = curr_row

    return grid


def find_target(
    grid: dict[int, tuple[int, int]],
    points: dict[int, tuple[int, int]],
    target_id: int,
) -> tuple[int, int]:
    transforms = [
        lambda r, c: (r, c),
        lambda r, c: (r, -c),
        lambda r, c: (-r, c),
        lambda r, c: (-r, -c),
        lambda r, c: (c, r),
        lambda r, c: (c, -r),
        lambda r, c: (-c, r),
        lambda r, c: (-c, -r),
    ]

    for transform in transforms:
        r1, c1 = transform(*grid[1])
        dr = points[1][0] - r1
        dc = points[1][1] - c1

        for node_id, (target_r, target_c) in points.items():
            r, c = transform(*grid[node_id])
            if (r + dr, c + dc) != (target_r, target_c):
                break
        else:
            r, c = transform(*grid[target_id])
            return r + dr, c + dc

    raise ValueError("No suitable orientation found!")


@timer
def get_answer_2(graph: defaultdict[int, list[int]], points, target_id):
    grid = build_grid(graph)
    res = find_target(grid, points, target_id)
    return res


def main():
    file = "input.txt"
    graph = get_graph(file)
    print(get_answer(graph))

    if file == "test_input.txt":
        points = {
            1: (11, 20),
            2: (10, 22),
            3: (12, 20),
        }
        target_id = 7
    else:
        points = {
            1: (47, 30),
            2: (29, 59),
            3: (56, 35),
        }
        target_id = 2026

    print(get_answer_2(graph, points, target_id))


if __name__ == "__main__":
    main()
