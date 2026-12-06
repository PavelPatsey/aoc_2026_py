from collections import defaultdict, deque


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


def get_answer(graph):
    mapped = map(lambda x: bfs(x, graph), graph)
    min_node, _min_res = min(mapped, key=lambda x: x[1])
    return min_node


def main():
    file = "input.txt"
    graph = get_graph(file)
    print(get_answer(graph))


if __name__ == "__main__":
    main()
