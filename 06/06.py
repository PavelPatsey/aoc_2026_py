from collections import defaultdict, deque


def get_graph(input_file: str):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    print(data)
    graph = defaultdict(set)
    for x in data:
        a, b = x.strip().split("-")
        x = int(a)
        for y in b.split(","):
            y = int(y)
            graph[x].add(y)
            graph[y].add(x)

    return graph


def bfs(start: int, graph: defaultdict[int, set]) -> tuple[int, int]:
    visited = {start}
    queue = deque([[start]])
    res = 0

    while queue:
        res += 1
        nodes = queue.popleft()
        lst = []
        for node in nodes:
            for n in graph[node]:
                if n not in visited:
                    lst.append(n)
                    visited.add(n)
        if lst:
            queue.append(lst)
    print(f"{start=} {res=}")
    return start, res


def get_answer(graph):
    min_res = float("inf")
    min_node = float("inf")
    for start in graph.keys():
        node, res = bfs(start, graph)
        if res < min_res:
            min_node, min_res = node, res
        # res = min(bfs(node, graph), res)
    return min_node


def main():
    file = "input.txt"
    graph = get_graph(file)
    print(graph)
    print(get_answer(graph))


if __name__ == "__main__":
    main()
