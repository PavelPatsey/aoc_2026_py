from copy import deepcopy


def get_data(input_file: str):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    return data


def get_grid(data) -> list[list[str]]:
    return [[x for x in row] for row in data]


def show_grid(grid):
    rows = len(grid)
    for r in range(rows):
        print("".join(grid[r]))


def prepare_grid(input_grid) -> list[list[str]]:
    grid = deepcopy(input_grid)
    rows = len(grid)
    cols = len(grid[0])
    grid[0][0] = "F"
    grid[0][cols - 1] = "7"
    grid[rows - 1][0] = "L"
    grid[rows - 1][cols - 1] = "J"
    return grid


def main():
    file = "test_input.txt"
    data = get_data(file)
    grid = get_grid(data)

    prepared_grid = prepare_grid(grid)
    show_grid(prepared_grid)
    # print(get_answer(grid))


if __name__ == "__main__":
    main()
