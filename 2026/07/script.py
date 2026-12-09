from csv import reader
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import numpy as np


###### START OF ACTUAL CODE ######
@dataclass(frozen=True)
class Is_at:
    x: int
    y: int


@dataclass(frozen=True)
class From:
    shift_x: int
    shift_y: int
    start: str


@dataclass(frozen=True)
class Between:
    first: str
    second: str


def parse_input_str(inputs_str):
    instructions = {}
    for row in inputs_str:
        if "is at" in row:
            name, x_and_y = row.split(" is at ")
            x, y = [int(n) for n in x_and_y.split(",")]
            instructions[name] = Is_at(x=x, y=y)
        elif "from" in row:
            name_and_coords, start = row.split(" from ")
            name, shift = name_and_coords.split(" is ")
            shift_x, shift_y = [int(n) for n in shift.split(",")]
            instructions[name] = From(shift_x=shift_x, shift_y=shift_y, start=start)
        elif "between" in row:
            name, first_and_second = row.split(" is between ")
            first, second = first_and_second.split(" and ")
            instructions[name] = Between(first=first, second=second)
    return instructions


def find(instructions, target):

    @lru_cache
    def find_position(current):
        match current:
            case Is_at():
                return np.array([current.x, current.y])
            case From():
                start = find_position(
                    instructions[current.start],
                )
                return start + np.array([current.shift_x, current.shift_y])
            case Between():
                first_position = find_position(instructions[current.first])
                second_position = find_position(instructions[current.second])
                return (first_position + second_position) / 2

    return tuple(find_position(instructions[target]))


def problem1(instructions):
    return find(instructions, "SHOVEL")


def problem2(instructions):
    if filename != "input":
        return
    return find(instructions, "DFKC")
    """
    X is -62,-298 from DFKC
    RBRW is -62,-298 from DFKC
    GN is between RBRW and GRM
    GN is between GRM and CGCSW
    CGCSW is -185,+321 from RBRC
    """


###### END OF ACTUAL CODE ######


def read(filename):
    file_path = Path(__file__).parent / f"{filename}.txt"
    with open(file_path, "r") as file:
        return [row.strip() for row in file.readlines()]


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
        (problem1, "input_example"): (10185, 13797),
        (problem1, "input"): (19621, 15815),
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
