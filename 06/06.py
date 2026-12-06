from collections import defaultdict

def get_graph(input_file: str):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    print(data)
    graph = defaultdict(set)
    for x in data:
        a,b=x.strip().split("-")
        x = int(a)
        for y in b.split(","):
            y = int(y)
            graph[x].add(y)
            graph[y].add(x)

    return graph


def get_answer(graph):
    pass


def main():
    file = "test_input.txt"
    graph = get_graph(file)
    print(graph)
    print(get_answer(graph))


if __name__ == "__main__":
    main()
