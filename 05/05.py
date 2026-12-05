def get_buttons(input_file):
    with open(input_file, "r") as file:
        data = file.read().strip().split()
    buttons = [x.strip("[]") for x in data]
    return buttons


def get_answer(data):
    return


def main():
    file = "test_input.txt"
    buttons = get_buttons(file)
    print(buttons)
    print(get_answer(buttons))


if __name__ == "__main__":
    main()
