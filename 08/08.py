def get_data(input_file: str):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    seed = data[0].strip().split()[1]
    start = int(data[1].strip().split()[-1])
    length = int(data[2].strip().split()[-1])
    return seed, start, length


def get_password(seed: str, start: int, length: int) -> str:
    new_seed = seed
    i = 0
    while len(new_seed) < start + length:
        part = new_seed[i : i + i + 1]
        part = part[::-1]
        new_seed += part
        i += 1
    password = new_seed[start - 1 : start - 1 + length]
    return password


def main():
    file = "input.txt"
    seed, start, length = get_data(file)
    print(seed, start, length)
    print(get_password(seed, start, length))


if __name__ == "__main__":
    main()
