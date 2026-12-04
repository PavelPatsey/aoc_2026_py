def get_data(input_file):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    return data


def split_into_chunks(barcode: str, n: int) -> list[str]:
    chunks = []
    for i in range(0, len(barcode), n):
        chunk = barcode[i : i + n].ljust(n, "?")
        chunks.append(chunk)
    return chunks


def resolve_instruction(chunks: list[str]) -> str | None:
    res = []
    for c in range(len(chunks[0])):
        chars = set()
        for r in range(len(chunks)):
            chars.add(chunks[r][c])

        if len(chars) == 1:
            res.append(chars.pop())
        elif "?" in chars and len(chars) == 2:
            chars.remove("?")
            res.append(chars.pop())
        elif len(chars) >= 2:
            return None
        else:
            raise AssertionError(f"Error chars case! {chars=}")
    return "".join(res)


def find_instruction(barcode: str) -> str:
    for i in range(1, len(barcode)):
        chunks = split_into_chunks(barcode, i)
        instruction = resolve_instruction(chunks)
        if instruction:
            return instruction
    return barcode


def get_answer(data) -> int:
    res = 0
    for barcode in data:
        instruction = find_instruction(barcode)
        res += len(instruction)
    return res


def get_answer_2(data) -> int:
    barcode = "".join(data)
    instruction = find_instruction(barcode)
    return len(instruction)


def main():
    file = "input.txt"
    data = get_data(file)
    print(get_answer(data))
    print(get_answer_2(data))


if __name__ == "__main__":
    assert split_into_chunks("rgbrgbrgbr", 2) == ["rg", "br", "gb", "rg", "br"]
    assert split_into_chunks("rgbrgbrgbr", 3) == ["rgb", "rgb", "rgb", "r??"]

    assert split_into_chunks("?rv", 1) == ["?", "r", "v"]
    assert split_into_chunks("?rv", 2) == ["?r", "v?"]

    assert resolve_instruction(["rg", "br", "gb", "rg", "br"]) is None
    assert resolve_instruction(["rgb", "rgb", "rgb", "r??"]) == "rgb"
    assert resolve_instruction(["?r", "v?"]) == "vr"

    assert find_instruction("rgbrgbrgbr") == "rgb"
    assert find_instruction("?rv") == "vr"
    assert find_instruction("o??v???y") == "o?yv?"  # "ovyvo"
    assert find_instruction("??bg?v??") == "?vbg"  # "bvbg"
    assert find_instruction("???") == "?"

    main()
