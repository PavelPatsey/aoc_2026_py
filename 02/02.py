PATTERN = "roygbv"


def get_data(input_file) -> str:
    with open(input_file, "r") as file:
        data = file.read().strip()
    return data


def get_dist(from_pos: int, to_letter: str) -> int:
    to_pos = PATTERN.find(to_letter)
    res = to_pos - from_pos if to_pos > from_pos else len(PATTERN) - (from_pos-to_pos)
    return res


def get_answer(program):
    res = 0
    from_indx = 0
    for to_letter in program:
        dx = get_dist(from_indx, to_letter)
        res += dx
        from_indx = (from_indx + dx) % len(PATTERN)
    return res


def main():
    file = "input.txt"
    program = get_data(file)
    print(get_answer(program))


if __name__ == "__main__":
    main()
