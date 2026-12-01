import math
from collections import Counter


def get_data(input_file):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    return [int(x) for x in data]


def get_answer(data) -> tuple[int, int]:
    counter = Counter(data).most_common()
    res_1 = math.prod(x for x, _ in counter[:3])
    res_2 = math.prod(x for x, _ in counter[-3:])
    return res_1, res_2


def main():
    file = "input.txt"
    data = get_data(file)
    res_1, res_2 = get_answer(data)
    print(res_1)
    print(res_2)


if __name__ == "__main__":
    main()
