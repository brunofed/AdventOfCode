from csv import reader
from math import sqrt
from pathlib import Path

###### START OF ACTUAL CODE ######


def parse_input_str(inputs_str):
    seed = inputs_str[0].split(": ")[1]
    password_start = int(inputs_str[1].split(": ")[1])
    password_length = int(inputs_str[2].split(": ")[1])
    return seed, password_start, password_length


def problem1(inputs):
    seed, password_start, password_length = inputs
    inverse_triangular_num = lambda x: int((sqrt(8 * x + 1) - 1) / 2)
    steps = inverse_triangular_num(password_start) + 2  # a couple extra steps just to be sure
    password = seed
    for n in range(steps):
        start = n
        end = 2 * n
        password += "".join(reversed(password[start : end + 1]))  # don't trust the string[start:end:-1] syntax!
    return password[password_start - 1 : password_start + password_length - 1]


def problem2(inputs):
    seed, password_start, password_length = inputs
    password_start += 100000000000000
    l = len(seed)


###### END OF ACTUAL CODE ######


def read(filename):
    file_path = Path(__file__).parent / f"{filename}.txt"
    with open(file_path, "r") as file:
        return [row[0] for row in reader(file)]


def advanced_read(
    filename,
    blank_rows=False,
    rows_with_spaces=False,
):
    file_path = Path(__file__).parent / f"{filename}.txt"
    with open(file_path, "r") as file:
        if blank_rows:
            grouped_rows = [[]]
            idx = 0
            for row in reader(file):
                if row:
                    grouped_rows[idx].append(row[0])
                else:
                    grouped_rows.append([])
                    idx += 1
            return grouped_rows
        if rows_with_spaces:
            lines = file.readlines()
            return [line.rstrip() for line in lines]
        return [row[0] for row in reader(file)]


if __name__ == "__main__":
    expected_results = {
        (problem1, "input_example"): "dceacbed",
        (problem1, "input"): "mdjtkvmdqwdjwvmd",
        (problem2, "input_example"): "edebcaac",
        (problem2, "input"): None,
    }
    for filename in ["input_example", "input"]:
        inputs_str = read(filename)
        inputs = parse_input_str(inputs_str)

        for problem in (problem1, problem2):
            actual_result = problem(inputs)
            expected_result = expected_results[(problem, filename)]
            assert (
                actual_result == expected_result
            ), f"{problem.__name__},  {filename=}, {expected_result=}, {actual_result=}"
