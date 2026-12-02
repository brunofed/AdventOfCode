from collections import Counter, defaultdict
from csv import reader
from itertools import pairwise
from pathlib import Path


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


###### START OF ACTUAL CODE ######


def parse_input_str(inputs_str):
    return inputs_str[0]


s = "roygbv"
char_to_pos = {c: i for i, c in enumerate(s)}
char_to_pos["r"] = 6  # sorry
dist = lambda i, j: j - i if j > i else 6 - (i - j)  # oriented distance in Z/6Z


def problem1(inputs):
    waypoints = s[0] + inputs  # includes the starting point
    waypoints_num = [char_to_pos[c] for c in waypoints]
    return sum(dist(i, j) for i, j in pairwise(waypoints_num))


def problem2(inputs):
    c = Counter(char_to_pos[c] for c in inputs)
    distance = 0
    prev = 6
    for current in range(6, 0, -1):
        if not current in c:
            continue
        distance += dist(prev, current) + 6 * (c[current] - 1)
        prev = current
    return distance


###### END OF ACTUAL CODE ######

if __name__ == "__main__":
    expected_results = {
        (problem1, "input_example"): 16,
        (problem1, "input"): 3645,
        (problem2, "input_example2"): 32,
        (problem2, "input"): 2733,
    }

    for filename in ["input_example", "input_example2", "input"]:
        inputs_str = read(filename)
        inputs = parse_input_str(inputs_str)

        for problem in (problem1, problem2):
            if (filename == "input_example2" and problem == problem1) or (
                filename == "input_example" and problem == problem2
            ):
                continue
            actual_result = problem(inputs)
            expected_result = expected_results[(problem, filename)]
            assert (
                actual_result == expected_result
            ), f"{problem.__name__},  {filename=}, {expected_result=}, {actual_result=}"
