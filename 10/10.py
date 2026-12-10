def get_grids(input_file: str):
    with open(input_file, "r") as file:
        file_data = file.read().strip()

    grids = []
    for data in file_data.split("\n\n"):
        grid = [[x for x in line] for line in data.splitlines()]
        grids.append(grid)

    return grids


def show_grid(grid):
    rows = len(grid)
    for r in range(rows):
        print("".join(grid[r]))
    print()


def get_answer(grids):
    return


def main():
    file = "test_input.txt"
    grids = get_grids(file)
    for grid in grids:
        show_grid(grid)
    print(get_answer(grids))


if __name__ == "__main__":
    main()
