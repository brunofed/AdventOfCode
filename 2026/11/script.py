import re
from csv import reader
from operator import gt, lt
from pathlib import Path

###### START OF ACTUAL CODE ######


def parse_input_str(inputs_str):
    instructions = []
    for row in inputs_str:
        if "if" in row:
            row += " else acc"
        instructions.append(row.split(" = ")[1])
    return instructions


def problem1(instructions):
    acc = 2026
    for instruction in instructions:
        acc = eval(instruction)
    return acc


def parse_instruction(instruction):
    PATTERN = re.compile(r"^acc \+ (-?\d+) if acc ([<>]) (-?\d+) else acc$")
    m = PATTERN.fullmatch(instruction.strip())
    if not m:
        raise ValueError(f"Unexpected rule format: {instruction!r}")
    n_str, op, a_str = m.groups()
    n = int(n_str)
    bound = int(a_str)
    inequality = gt if op == ">" else lt
    return n, bound, inequality


def problem2(instructions):
    results = {2026}
    for instruction in instructions[::-1]:
        current = results.pop()
        if " if " in instruction:
            # instruction is of the form
            # "acc + n if acc > bound else acc"
            # "acc + n if acc < bound else acc"
            # with n, bound that are integer numbers
            n, bound, inequality = parse_instruction(instruction)

            continue
        # instruction is of the form acc + n, with n an integer number
        n = int(instruction.split("acc + ")[1])
        results.add(current - n)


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
        (problem1, "input_example"): 3545,
        (problem1, "input"): None,
        (problem2, "input_example"): None,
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
