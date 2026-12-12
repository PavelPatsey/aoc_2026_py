import re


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


def show_grid(grid):
    rows = len(grid)
    for r in range(rows):
        print("".join(grid[r]))
    print()


def get_answer(recursive_rooms, mundane_rooms):
    return


def main():
    file = "test_input.txt"
    recursive_rooms, mundane_rooms = parse_rooms(file)
    print(get_answer(recursive_rooms, mundane_rooms))


if __name__ == "__main__":
    main()
