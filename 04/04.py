def get_data(input_file):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    return data


def make_chunks(barcode: str, n: int) -> list[str]:
    chunks = []
    for i in range(0, len(barcode), n):
        chunk = barcode[i : i + n].ljust(n, "?")
        chunks.append(chunk)
    return chunks


def check_instruction(chunks: list[str]) -> str | None:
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
            assert f"Error chars case! {chars=}"
    return "".join(res)


def make_instruction(barcode: str) -> str:
    for i in range(1, len(barcode)):
        chunks = make_chunks(barcode, i)
        inst = check_instruction(chunks)
        if inst:
            return inst
    return barcode


def get_answer(data):
    res = 0
    for barcode in data:
        instr = make_instruction(barcode)
        res += len(instr)
    return res


def get_answer_2(data):
    barcode = "".join(data)
    instr = make_instruction(barcode)
    return len(instr)


def main():
    file = "input.txt"
    data = get_data(file)
    print(get_answer(data))
    print(get_answer_2(data))


if __name__ == "__main__":
    assert make_chunks("rgbrgbrgbr", 2) == ["rg", "br", "gb", "rg", "br"]
    assert make_chunks("rgbrgbrgbr", 3) == ["rgb", "rgb", "rgb", "r??"]

    assert make_chunks("?rv", 1) == ["?", "r", "v"]
    assert make_chunks("?rv", 2) == ["?r", "v?"]

    assert check_instruction(["rg", "br", "gb", "rg", "br"]) == None
    assert check_instruction(["rgb", "rgb", "rgb", "r??"]) == "rgb"
    assert check_instruction(["?r", "v?"]) == "vr"

    assert make_instruction("rgbrgbrgbr") == "rgb"
    assert make_instruction("?rv") == "vr"
    assert make_instruction("o??v???y") == "o?yv?"  # "ovyvo"
    assert make_instruction("??bg?v??") == "?vbg"  # "bvbg"
    assert make_instruction("???") == "?"

    main()
