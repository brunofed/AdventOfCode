from csv import reader
from itertools import combinations
from pathlib import Path

import numpy as np
from tqdm import tqdm

###### START OF ACTUAL CODE ######


def parse_input_str(inputs_str):
    return np.array([[c for c in row] for row in inputs_str])


def problem1(inputs):
    n, m = inputs.shape
    assert n == m, "The input must be a square matrix"
    num_squares = 0
    for d in range(1, n):
        for i in range(n - d):
            for j in range(n - d):
                if all(inputs[a, b] == "#" for a, b in ((i, j), (i + d, j), (i, j + d), (i + d, j + d))):
                    num_squares += 1
    return num_squares


def problem2(inputs):
    positions = np.argwhere(inputs == "#")  # find all positions of "#" in the grid
    positions_set = {tuple(row.tolist()) for row in positions}  # convert to set of tuples for fast lookup
    is_position = lambda v: tuple(v.tolist()) in positions_set  # check if a point is in the set of positions

    num_squares = 0
    for a, b in tqdm(combinations(positions, 2)):
        # create the remaining vertices c,d of the square by rotating the vector ab
        ab = b - a
        c = b + ab @ np.array([[0, -1], [1, 0]])  # rotation matrix for 90 degrees
        if not is_position(c):
            continue
        d = c - ab
        if not is_position(d):
            continue
        num_squares += 1

    # perdonami Padre perché ho peccato, ma ho contato ogni quadrato 2 volte
    return num_squares // 2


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
        (problem1, "input_example"): 5,
        (problem1, "input"): 408,
        (problem2, "input_example"): 6,
        (problem2, "input"): 2529,
    }
    for filename in ["input_example", "input"]:
        inputs_str = read(filename)
        inputs = parse_input_str(inputs_str)

        for problem in (problem1, problem2):
            # ignore input_example for problem1 as it's wrong file
            if problem == problem1 and filename == "input_example":
                continue
            actual_result = problem(inputs)
            expected_result = expected_results[(problem, filename)]
            assert (
                actual_result == expected_result
            ), f"{problem.__name__},  {filename=}, {expected_result=}, {actual_result=}"
