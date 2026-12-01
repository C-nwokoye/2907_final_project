import parse_data
import pulp as plp

def get_puzzle(filename=None, puzzle_name=None):
    data = parse_data.load_data(filename)
    puzzle_names = list(data.keys())
    if puzzle_name in data: # does not check if the puzzle DNE
        print(f"Nonogram found. Opening {puzzle_name}.")
        return parse_data.parse_puzzle(data[puzzle_name])
    else:
        print(f"Nonogram not found. Opening {puzzle_names[0]}.")
        return parse_data.parse_puzzle(data[puzzle_names[0]])

def solve(n_rows, n_cols, row_constraints, col_constraints):
    rows, cols = range(n_rows), range(n_cols)
    prob = plp.LpProblem("prob", plp.LpMaximize)
    x = prob.add_variable_dict("x", (rows, cols), 0, 1, plp.LpBinary)
    # if x[row, col] == 1, then the square should be filled in. else left empty
    sr = prob.add_variable_dict("sr", (rows, cols), 0, 1, plp.LpBinary)
    sc = prob.add_variable_dict("sc", (rows, cols), 0, 1, plp.LpBinary)

    # if s[row, col] == 1, that means it is the start of one of the blocks of filled in squares
    yr = {} # yr[(r, i, j)] means that in row r, block i (from constraints, 0-indexed), begins at column j
    yc = {} # yc[(c, i, j)] means that in column c, block i (from constraints, 0-indexed), begins at column j

    for row, constraint in enumerate(row_constraints):
        prob += plp.lpSum(x[row, col] for col in cols) == sum(constraint) 
        # total num of tiles filled in per row constraint
        if constraint != (0,):
            prob += plp.lpSum(sr[row, col] for col in cols) == len(constraint)
    
    for col, constraint in enumerate(col_constraints):
        prob += plp.lpSum(x[row, col] for row in rows) == sum(constraint)
        # total num of tiles filled in per column constraint
        if constraint != (0,):
            prob += plp.lpSum(sc[row, col] for row in rows) == len(constraint)


    # checks number of blocks in each row
    for r in range(n_rows):
        for c in range(n_cols):
            prob += sr[r,c] <= x[r,c]
            if c == 0:
                prob += sr[r,c] == x[r,c] # if leftmost column
            else:
                # if column to the left is 1, this column cannot be a start
                prob += sr[r,c] <= 1 - x[r,c-1]

                # if this cell is filled and the previous is not, must be a start
                prob += sr[r,c] >= x[r,c] - x[r,c-1]
                # the condition of both cells being 1 is caught by the previous constraint

    # checks number of blocks in each column
    for r in range(n_rows):
        for c in range(n_cols):
            prob += sc[r,c] <= x[r,c]
            if r == 0:
                prob += sc[r,c] == x[r,c] # if top row
            else:
                # if column to the left is 1, this column cannot be a start
                prob += sc[r,c] <= 1 - x[r-1,c]

                # if this cell is filled and the above is not, must be a start
                prob += sc[r,c] >= x[r,c] - x[r-1,c]

    for row in range(n_rows):
        constraint = row_constraints[row]
        # constraint is a tuple of some arbitrary length (x,x,x,x)

        if constraint == (0,):
            continue
        prev_start = None
        for i in range(len(constraint)):
            early_start = sum(constraint[0:i]) + i # length of the blocks that come before plus the spaces between
            late_start = n_cols - sum(constraint[i:]) - len(constraint[i+1:]) # length of the blocks that come after and itself
            for j in range(early_start, late_start + 1):
                yr[(row, i, j)] = prob.add_variable(f"yr_{row}_{i}_{j}", 0, 1, plp.LpBinary)
            block_range = range(early_start, late_start + 1)
            prob += plp.lpSum(yr[(row, i, k)] for k in block_range) == 1

            start = plp.lpSum(k * yr[(row, i, k)] for k in block_range)
            if prev_start is not None:
                prob += start >= prev_start + constraint[i - 1] + 1   # L of the PREVIOUS block
            prev_start = start

    for col in range(n_cols):
        constraint = col_constraints[col]    
        if constraint == (0,):
            continue
        prev_start = None
        for i in range(len(constraint)):
            early_start = sum(constraint[0:i]) + i # length of the blocks that come before plus the spaces between
            late_start = n_rows - sum(constraint[i:]) - len(constraint[i+1:]) # length of the blocks that come after and itself
            for j in range(early_start, late_start + 1):
                yc[(col, i, j)] = prob.add_variable(f"yc_{col}_{i}_{j}", 0, 1, plp.LpBinary)
            block_range = range(early_start, late_start + 1)
            prob += plp.lpSum(yc[(col, i, k)] for k in block_range) == 1
    
            start = plp.lpSum(k * yc[(col, i, k)] for k in block_range)
            if prev_start is not None:
                prob += start >= prev_start + constraint[i - 1] + 1   # L of the PREVIOUS block
            prev_start = start

    covers = {(r, c): [] for r in rows for c in cols}   # cell -> list of yr vars that cover it

    for (r, i, j), var in yr.items():
        length = row_constraints[r][i]
        for c in range(j, j + length):          # the cells this placement covers
            prob += x[r, c] >= var              # direction 1: placed here -> filled
            covers[(r, c)].append(var)

    for (r, c), vars_covering in covers.items():
        prob += x[r, c] <= plp.lpSum(vars_covering)   # direction 2: filled -> covered

    covers = {(r, c): [] for r in rows for c in cols}   # cell -> list of yr vars that cover it
    
    for (c, i, j), var in yc.items():
        length = col_constraints[c][i]
        for r in range(j, j + length):          # the cells this placement covers
            prob += x[r, c] >= var              # direction 1: placed here -> filled
            covers[(r, c)].append(var)
    
    for (r, c), vars_covering in covers.items():
        prob += x[r, c] <= plp.lpSum(vars_covering)   # direction 2: filled -> covered

    prob += 0
    prob.solve()
    
    out = [[0 for _ in range(n_cols)] for _ in range(n_rows)]
    for r in range(n_rows):
        for c in range(n_cols):
            if plp.value(x[r,c]) > 0.6: out[r][c] = 1

    for r in range(n_rows):
        print(out[r])


def main():
    n_rows, n_cols, row_constraints, col_constraints = get_puzzle(filename="Nonogram_dataset_000.json", puzzle_name="1595_20x20")
    solve(n_rows, n_cols, row_constraints, col_constraints)

if __name__ == "__main__":
    main()

