from csv import reader
from pathlib import Path

###### START OF ACTUAL CODE ######


def period(string):
    n = len(string)
    if n == 0:
        return 0

    for period_length in range(1, n + 1):
        candidate_period = [None] * period_length
        correct_period = True

        # try to fill the first period_length entries of
        # candidate_period with the elements of string modulo period_length
        for i, char in enumerate(string):
            if char == "?":
                continue
            j = i % period_length
            if candidate_period[j] is None:
                # candidate_period[j] has not been filled yet
                candidate_period[j] = char
            elif candidate_period[j] != char:
                # candidate_period[j] has been filled already with something else,
                # so char is incompatible with it
                # and it does not constitute a periodic sequence of length period_length
                correct_period = False
                break
            # otherwise (if the code arrives here), it means that char in position i % period_length
            # is compatible with the assumption that candidate_period is the period of length period_length

        if correct_period:
            # this period_length assumption was never falsified while processing string
            return period_length

    # if no period_length works, output as the default period the length of string
    return n


def parse_input_str(inputs_str):
    return inputs_str


def problem1(barcodes):
    return sum(period(barcode) for barcode in barcodes)


def problem2(inputs):
    barcode = "".join(inputs)
    return period(barcode)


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
        (problem1, "input_example"): 31,
        (problem1, "input"): 7971,
        (problem2, "input_example"): 16,
        (problem2, "input"): 1655,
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
