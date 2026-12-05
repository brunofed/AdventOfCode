from csv import reader
from itertools import product
from pathlib import Path
from typing import Callable, NamedTuple

import networkx as nx

###### START OF ACTUAL CODE ######


class Instruction(NamedTuple):
    function: Callable
    value: int | None = None
    other_value: int | None = None


def simple_value(current, new):
    return current * 10 + new


def star(current, new):
    return current * new


def slash(current, new):
    return current // new


def arrow(current, old_value, new_value):
    return int(str(current).replace(str(old_value), str(new_value)))


def octal(current):
    return int(oct(current)[2:])


def backspace(current):
    return current // 10


def apply_instruction(current, function, value1, value2):
    if value2 is None:
        if value1 is None:
            return function(current)
        return function(current, value1)
    return function(current, value1, value2)


def parse_input_str(inputs_str):
    instructions = []
    for part in inputs_str.split():
        content = part[1:-1]
        try:
            instructions.append(Instruction(simple_value, int(content)))
            continue
        except ValueError:
            pass
        if content[0] == "*":
            instructions.append(Instruction(star, int(content[1])))
            continue
        elif content[0] == "/":
            instructions.append(Instruction(slash, int(content[1])))
            continue
        elif content[1:3] == "->":
            instructions.append(Instruction(arrow, int(content[0]), int(content[3])))
            continue
        elif content == "oct":
            instructions.append(Instruction(octal))
            continue
        elif content == "bksp":
            instructions.append(Instruction(backspace))
            continue
        raise ValueError("unknwon instruction")
    return instructions


def problem1(instructions):
    results = set()
    for three_instructions in product(instructions, repeat=3):
        current = 0
        for instruction in three_instructions:
            function, value1, value2 = instruction
            current = apply_instruction(current, function, value1, value2)
        results.add(current)
    return sum(results)


def problem2(instructions):
    G = nx.DiGraph()
    G.add_nodes_from(range(10**4))
    for u in G.nodes():
        for instruction in instructions:
            function, value1, value2 = instruction
            v = apply_instruction(u, function, value1, value2)
            if v in G and v != u:  # this checks for "at most 4 digits"
                G.add_edge(u, v)
    return sum(nx.descendants(G, 0) | {0})


###### END OF ACTUAL CODE ######


def read(filename):
    file_path = Path(__file__).parent / f"{filename}.txt"
    with open(file_path, "r") as file:
        return list(reader(file))[0][0]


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
        (problem1, "input_example"): 4268,
        (problem1, "input"): 21505,
        (problem2, "input_example"): 35332647,
        (problem2, "input"): 39105514,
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
