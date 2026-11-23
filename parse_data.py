import json
import os

FOLDER_PATH = "data/"
DEFAULT_FILE = "Nonogram_dataset_000.json"

def load_data(filename="") -> dict:
    
    full_path = os.path.join(FOLDER_PATH, filename) if filename else ""

    if os.path.isfile(full_path):
        print(f"Opening {filename}")
        with open(full_path) as f:
            return json.load(f)["data"]
    else:
        print(f"File not found in {FOLDER_PATH}. Opening {DEFAULT_FILE}.")
        with open(FOLDER_PATH+DEFAULT_FILE) as f:
            return json.load(f)["data"]



def parse_puzzle(entry: dict):
    puzzle = entry["problem"]
    lines = puzzle.strip().split("\n") # lines is a list of constraints
    n_rows, n_cols = [int(x) for x in lines[0].split()] # first index is row col
    col_constraints = lines[1:n_cols+1]
    row_constraints = lines[n_cols+1:]
    for i, c in enumerate(col_constraints):
        col_constraints[i] = tuple([int(x) for x in c.strip().split()])

    for i, r in enumerate(row_constraints):
        row_constraints[i] = tuple([int(x) for x in r.strip().split()])

    return n_rows, n_cols, row_constraints, col_constraints


def main():
    data = load_data()
    print(parse_puzzle(data["396_20x20"]))


if __name__ == "__main__":
    main()
