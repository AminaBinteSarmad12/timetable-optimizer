# Timetable Optimizer (CCP B01)

Creates clash-free university timetables and repairs them when a room or teacher becomes unavailable. It uses synthetic data.

## Features
- Hard-constraint checker
- Greedy baseline
- CSP solver (backtracking, MRV, forward checking)
- Preference scoring and hill climbing
- A* repair that moves as few classes as possible
- OR-Tools CP-SAT solver and `.ics` calendar export

## Technology
Python 3, OR-Tools, unittest.

## Setup (Windows Command Prompt)
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python src\csp.py data\feasible.json
    python src\score.py data\feasible.json
    python src\repair.py data\feasible.json room R2
    python src\repair.py data\feasible.json teacher T1 Mon
    python src\ortools_solver.py data\feasible.json
    python src\export_ics.py data\feasible.json
    python src\experiments.py
    python -m unittest discover tests

## Course concepts
| Topic | Component | Evidence |
|---|---|---|
| Constraint satisfaction | `src/csp.py` | `tests/test_csp.py` |
| Informed search (A*) | `src/repair.py` | `tests/test_repair.py`, `results/repair.csv` |
| Utility-based decisions | `src/score.py` | `results/solvers.csv` |

## Results
| Dataset | Method | Placed | Penalty (lower is better) |
|---|---|---|---|
| feasible | greedy | 14/14 | 16 |
| feasible | CSP | 14/14 | 18 |
| feasible | CSP + hill climbing | 14/14 | 0 |
| feasible | OR-Tools | 14/14 | 0 |
| tight | greedy | 1/2 | n/a |
| tight | CSP | 2/2 | 0 |

| Disruption | A* classes moved | Greedy rebuild classes moved |
|---|---|---|
| Room R1 closed | 9 | 14 |
| Room R2 closed | 1 | 12 |
| T1 away Monday | 2 | 12 |

`tight.json` was designed to show a case where greedy fails. Times are in `results/`.

## Limitations
- Small synthetic datasets; performance on a real university is untested.
- A* minimises moved classes, not the penalty.
- Hill climbing can stop at a local optimum.
- Calendar export covers one fixed week.

## Tools explored beyond class
- **OR-Tools CP-SAT:** reached penalty 0, but adds a dependency, is harder to explain and was slower here than hill climbing. See `src/ortools_solver.py`.
- **iCalendar export:** creates `.ics` files, but covers only one fixed week with fixed slot times. See `src/export_ics.py`.
