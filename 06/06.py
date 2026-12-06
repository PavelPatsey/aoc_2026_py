from collections import defaultdict, deque


def get_graph(input_file: str):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    graph = defaultdict(set)
    for x in data:
        a, b = x.strip().split("-")
        v = int(a)
        us = [int(x) for x in b.split(",")]
        for u in us:
            graph[v].add(u)
            graph[u].add(v)

    return graph


def bfs(start: int, graph: defaultdict[int, set[int]]) -> tuple[int, int]:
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
    min_res = float("inf")
    min_node = float("inf")
    for start in graph.keys():
        node, res = bfs(start, graph)
        if res < min_res:
            min_node, min_res = node, res
    return min_node


def main():
    file = "input.txt"
    graph = get_graph(file)
    print(get_answer(graph))


if __name__ == "__main__":
    main()
