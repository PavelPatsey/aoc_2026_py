from utils import timer


def get_data(input_file: str):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    seed = data[0].strip().split()[1]
    start = int(data[1].strip().split()[-1])
    length = int(data[2].strip().split()[-1])
    return seed, start, length


@timer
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


def find_step(tail_len: int) -> int:
    lo = 1
    hi = tail_len
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * (mid + 1) // 2 >= tail_len:
            hi = mid
        else:
            lo = mid + 1
    return lo


def get_pos(pos: int, seed: str) -> int:
    # print(f"{pos=}")
    if pos <= len(seed):
        return pos
    tail_len = pos - len(seed)

    step = find_step(tail_len)

    # print(f"{step=}")
    tail_pos = step * (step + 1) // 2
    # print(f"{tail_pos=}")
    step_pos = len(seed) + tail_pos
    # print(f"{step_pos=}")
    prev_step_pos = step_pos - step
    # print(f"{prev_step_pos=}")
    pos_in_slice = pos - prev_step_pos
    # print(f"{pos_in_slice=}")

    slice_pos = step
    # print(f"{slice_pos=}")
    new_pos = slice_pos + step - pos_in_slice
    # print(f"{new_pos=}")
    # print()

    return get_pos(new_pos, seed)


@timer
def get_password_2(seed: str, start: int, length: int) -> str:
    password = []
    for i in range(length):
        pos = get_pos(start + i, seed)
        indx = pos - 1
        letter = seed[indx]
        password.append(letter)
    return "".join(password)


def main():
    file = "input.txt"
    seed, start, length = get_data(file)
    print(seed, start, length)
    print(get_password(seed, start, length))

    print(get_password_2(seed, start, length))
    print(get_password_2(seed, start + 100000000000000, length))


def test():
    seed = "abcde"
    assert get_pos(1, seed) == 1
    assert get_pos(4, seed) == 4
    assert get_pos(5, seed) == 5

    assert get_pos(6, seed) == 1
    assert get_pos(7, seed) == 3
    assert get_pos(8, seed) == 2
    assert get_pos(9, seed) == 5
    assert get_pos(10, seed) == 4
    assert get_pos(11, seed) == 3
    assert get_pos(12, seed) == 3


if __name__ == "__main__":
    test()

    main()
