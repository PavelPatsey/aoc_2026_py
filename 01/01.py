from collections import Counter

def get_data(input_file):
    with open(input_file, "r") as file:
        data = file.read().splitlines()
    ids = [int(x) for x in data]
    return ids


def get_answer(data):
    counter = Counter(data)
    print(counter)
    sorted_counter = sorted(counter.items(), key=lambda x:x[1], reverse=True)
    print(sorted_counter)
    return sorted_counter[0][0]*sorted_counter[1][0]*sorted_counter[2][0]

def get_answer_2(data):
    counter = Counter(data)
    print(counter)
    sorted_counter = sorted(counter.items(), key=lambda x:x[1], reverse=True)
    print(sorted_counter)
    return sorted_counter[-1][0]*sorted_counter[-2][0]*sorted_counter[-3][0]

def main():
    file = "input.txt"
    data = get_data(file)
    print(data)
    print(get_answer(data))
    print(get_answer_2(data))


if __name__ == "__main__":
    main()
