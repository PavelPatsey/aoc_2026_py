PATTERN = "roygbv"


def get_data(input_file) -> str:
    with open(input_file, "r") as file:
        data = file.read().strip()
    return data


def get_dist(from_letter: str, to_letter: str) -> int:
    from_pos = PATTERN.find(from_letter)
    to_pos = PATTERN.find(to_letter)
    res = to_pos - from_pos if to_pos > from_pos else len(PATTERN) - (from_pos - to_pos)
    return res


def get_answer(program: str) -> int:
    res = 0
    from_indx = 0
    for to_letter in program:
        from_letter = PATTERN[from_indx]
        dx = get_dist(from_letter, to_letter)
        res += dx
        from_indx = (from_indx + dx) % len(PATTERN)
    return res


def get_answer_2(program: str) -> int:
    sorted_list = sorted(program, key=lambda x: get_dist("r", x), reverse=True)
    sorted_program = "".join(sorted_list)
    res = get_answer(sorted_program)
    return res


def main():
    file = "input.txt"
    program = get_data(file)
    print(get_answer(program))
    print(get_answer_2(program))


if __name__ == "__main__":
    main()
