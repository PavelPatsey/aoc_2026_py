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


def program_without(index: int, program: str) -> str:
    new_program = program[:index] + program[index + 1:]
    return new_program


def get_answer_2(input_program: str) -> int:
    program = input_program
    rearranged = ""
    from_letter = "r"
    while program:
        max_letter = max(program, key=lambda x: get_dist(from_letter, x))
        max_index = program.find(max_letter)
        program = program_without(max_index, program)
        rearranged += max_letter
    res = get_answer(rearranged)
    return res


def main():
    file = "input.txt"
    program = get_data(file)
    print(get_answer(program))
    print(get_answer_2(program))


if __name__ == "__main__":
    main()
