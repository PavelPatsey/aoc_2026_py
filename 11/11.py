def get_data(input_file: str):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    return data


def get_answer(data):
    acc = 2026
    for inst in data:
        expr = inst.split("=")[1]
        if "if" in expr:
            expr = expr + " else acc"
        acc = eval(expr)
        print(f"{acc=}")
    return acc


def main():
    file = "input.txt"
    data = get_data(file)
    print(data)
    print(get_answer(data))


if __name__ == "__main__":
    main()
