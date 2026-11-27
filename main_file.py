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
    # if x[row, col] == 1, then the square should be filled in. else left empty
    s = prob.add_variable_dict("s", (rows, cols), 0, 1, plp.LpBinary)
    # if s[row, col] == 1, that means it is the start of one of the blocks of filled in squares


    for r in n_rows:
        for c in n_cols:
            prob += s[r,c] <= x[r,c]
            if c == 0:
                prob += s[r,c] == x[r,c] # if leftmost column
            else:
                # if column to the left is 1, this column cannot be a start
                prob += s[r,c] <= 1 - x[r,c-1]

                # if this cell is filled and the previous is not, must be a start
                prob += s[r,c] >= x[r,c] - x[r,c-1]
                # the condition of both cells being 1 is caught by the previous constraint

    for r in n_rows:
        for c in n_cols:
            prob += s[r,c] <= x[r,c]
            if r == 0:
                prob += s[r,c] == x[r,c] # if top row
            else:
                # if column to the left is 1, this column cannot be a start
                prob += s[r,c] <= 1 - x[r-1,c]

                # if this cell is filled and the above is not, must be a start
                prob += s[r,c] >= x[r,c] - x[r-1,c]



    for row, constraint in enumerate(row_constraints):
        prob += plp.lpSum(x[row, col] for col in cols) == sum(constraint) 
        # total num of blocks filled in per row constraint

        prob += plp.lpSum(s[row, col] for col in cols) == len(constraint)

    for col, constraint in enumerate(col_constraints):
            prob += plp.lpSum(x[row, col] for row in rows) == sum(constraint)
            # total num of blocks filled in per column constraint


    

solve()



