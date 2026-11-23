import parse_data
import pulp as plp

def get_puzzle(filename=None, puzzle_name=None):
    filename = None
    data = parse_data.load_data(filename)
    puzzle_names = list(data.keys())
    if puzzle_name in data: # does not check if the puzzle DNE
        return parse_data.parse_puzzle(data[puzzle_name])
    else:
        print(f"Nonogram not found. Opening {puzzle_names[0]}")
        return parse_data.parse_puzzle(data[puzzle_names[0]])

def solve():
    n_rows, n_cols, row_constraints, col_constraints = get_puzzle()
    rows, cols = range(n_rows), range(n_cols)
    prob = plp.LpProblem("prob", plp.LpMaximize)
    x = prob.add_variable_dict("x", (rows, cols), 0, 1, plp.LpBinary)
    # if variable_dict[row, col] == 1, then the square should be filled in. else left empty




