from csv import reader
from itertools import combinations, product
from pathlib import Path

import networkx as nx
import numpy as np
from matplotlib import pyplot as plt

###### START OF ACTUAL CODE ######


def parse_input_str(inputs_str):
    adjacencies = {}
    for row in inputs_str:
        v = int(row[0])
        neighbors = [int(u_str) for u_str in row[1].split(",")]
        adjacencies[v] = neighbors
    return nx.from_dict_of_lists(adjacencies)


def plot_graph(
    G: nx.Graph,
) -> None:
    plt.figure(figsize=(6, 6))
    nx.draw(G, pos=nx.spring_layout(G), with_labels=True, node_color="lightblue", edge_color="gray", node_size=600)
    plt.axis("off")
    plt.tight_layout()
    plt.show()


def problem1(G):
    return nx.center(G)[0]


def solve_system_l1_equations(points, distances):
    # this solves a system of 3 equations which represent l1-distances from 3 points, like the one below
    # |x-47|+|y-30| = 35
    # |x-29|+|y-59| = 12
    # |x-56|+|y-35| = 39

    # first sort the x and y axis according to the coordinates of the points
    interval_breaks_x = sorted(a for a, _ in points)
    interval_breaks_y = sorted(b for _, b in points)
    solutions = set()
    for x_cut, y_cut in product(interval_breaks_x, interval_breaks_y):
        # for each equation, determine if its absolute values change the sign of what's inside
        # based on where x and y fall
        sign_x = [1 if x_cut >= a else -1 for a, _ in points]
        sign_y = [1 if y_cut >= b else -1 for _, b in points]
        # from
        # |x-a| + |y-b| = d
        # we get the +1/-1 signs and replace the absolute value
        # |x-a| = s_x(x-a), |y-b| = s_y(y-b)
        # substitute
        # s_x*x - s_x*a + s_y*y - s_y*b = d
        # move all variables to lhs and all numbers to rhs
        # s_x*x + s_y*y = d + s_x*a + s_y*b
        rhs = [distances[i] + sign_x[i] * points[i][0] + sign_y[i] * points[i][1] for i in range(3)]

        # now it's a linear system (of 3 equations in 2 variables) and can solve it easily
        for i, j in combinations(range(3), 2):  # we need to check any pair of equations
            # matrix of coefficients (they are all +1/-1 btw)
            A = np.array([[sign_x[i], sign_y[i]], [sign_x[j], sign_y[j]]], dtype=float)
            if np.isclose(np.linalg.det(A), 0):
                continue

            # now the system admits solution
            x, y = np.linalg.solve(A, [rhs[i], rhs[j]])

            # if it's a solution that falls inside all product of interval, i.e. a solution for all equations
            # we found the final solution
            if all(abs(x - a) + abs(y - b) == d for (a, b), d in zip(points, distances)):
                # return int(x), int(y)
                solutions.add((int(x), int(y)))

    return solutions


def problem2(G):
    if filename == "input":
        id_to_coords = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
        target_id = 2026
    else:
        id_to_coords = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        target_id = 7

    dist_from_target = nx.shortest_path_length(G, source=target_id)
    points = []
    distances = []
    for id, coords in id_to_coords.items():
        points.append(coords)
        distances.append(dist_from_target[id])

    # the coordinates x,y of target satisfy a system of 3 linear equations with absolute value (due to how distance in a grid works)
    # d_l1(1, target) = dist_1
    # d_l1(2, target) = dist_2
    # d_l1(3, target) = dist_3
    # where d_l1 is the l1-distance, i.e. d_l1(P,Q) = abs(P_x - Q_x) + abs(P_y - Q_y)

    return solve_system_l1_equations(points, distances)


###### END OF ACTUAL CODE ######


def read(filename):
    file_path = Path(__file__).parent / f"{filename}.txt"
    with open(file_path, "r") as file:
        return [row.strip().split("-") for row in file.readlines()]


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
        (problem1, "input_example"): 6,
        (problem1, "input"): 1024,
        (problem2, "input_example"): {(12, 22)},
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
