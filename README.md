# Advent of Code 2026

Python solutions to Part One of the 12-day 2026 event, one directory and commit per day.

## Run your personal input

1. After signing in to Advent of Code, open a day's **Get your puzzle input** link.
2. Save its plain-text contents as `day01/input.txt` (or `day02/input.txt`, through `day12/input.txt` for the corresponding day). Keep the final newline if present.
3. From the repository root, run:

```sh
python run.py 1
python run.py 12
```

The runner reads that day's `input.txt` and prints its Part One answer. To keep inputs elsewhere, use `python run.py 1 --input /path/to/my-input.txt`. Each `dayXX/solution.py` can also read standard input directly (`python day01/solution.py < day01/input.txt`). Run a day's tests with `python -m unittest discover -s day01`, or the runner tests with `python -m unittest test_runner.py`.

Personal puzzle inputs and `.env` credentials are ignored by Git and must not be committed or shared in a PR. Puzzle text is not included. Part Two is not included yet; these implementations have been checked against public examples, not your personal inputs. Solutions are submitted for review on a feature branch.
