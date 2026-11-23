import parse_data

filename = None
data = parse_data.load_data(filename)
puzzle_names = list(data.keys())
n_rows, n_cols, row_constraints, col_constraints = parse_data.parse_puzzle(data[puzzle_names[0]])
