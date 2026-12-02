# Nonogram Solver

## Setup

Requires Python 3. Install the dependencies:

```
python3 -m pip install -r requirements.txt
```

## Run

```
python3 main_file.py
```

This loads a puzzle from `Nonogram_dataset_000.json`, solves it, prints the solution grid and displays it graphically.

## Choosing a puzzle

Change `filename` and `puzzle_name` in `main()` in `main_file.py`:

```python
get_puzzle(filename="Nonogram_dataset_000.json", puzzle_name="1595_20x20")
```

