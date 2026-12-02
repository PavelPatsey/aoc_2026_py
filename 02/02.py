PATTERN = "roygbv"
LETTER_TO_INDEX = {letter: i for i, letter in enumerate(PATTERN)}
LEN_PATTERN = len(PATTERN)


def get_data(input_file) -> str:
    with open(input_file, "r") as file:
        data = file.read().strip()
    return data


def get_dist(from_letter: str, to_letter: str) -> int:
    from_pos = LETTER_TO_INDEX[from_letter]
    to_pos = LETTER_TO_INDEX[to_letter]
    res = LEN_PATTERN if from_pos == to_pos else (to_pos - from_pos) % LEN_PATTERN
    return res


def get_answer(program: str) -> int:
    res = 0
    from_letter = "r"
    for to_letter in program:
        dx = get_dist(from_letter, to_letter)
        res += dx
        from_letter = to_letter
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
