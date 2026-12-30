import csv
import os
import time
from collections import Counter

from csp import solve
from greedy import greedy
from loader import load
from ortools_solver import solve_ortools
from repair import disrupt, repair
from score import improve, penalty


def csp_improved(data):
    timetable = solve(data)[0]
    return None if timetable is None else improve(data, timetable)


METHODS = {
    "greedy": lambda data: greedy(data)[0],
    "csp": lambda data: solve(data)[0],
    "csp+hill": csp_improved,
    "ortools": solve_ortools,
}


def timed(function, *args):
    start = time.perf_counter()
    result = function(*args)
    return result, round((time.perf_counter() - start) * 1000, 2)


def moved(old, new):
    key = lambda t: Counter((e["course"], e["day"], e["slot"], e["room"]) for e in t)
    return sum((key(old) - key(new)).values())


def save(path, rows):
    with open(path, "w", newline="") as f:
        csv.writer(f).writerows(rows)
    for row in rows:
        print(*row, sep=" | ")
    print()


if __name__ == "__main__":
    os.makedirs("results", exist_ok=True)

    rows = [["dataset", "method", "placed", "required", "penalty", "ms"]]
    for name in ["feasible", "tight", "impossible"]:
        data = load(f"data/{name}.json")
        required = sum(c["sessions"] for c in data["courses"].values())
        for method, function in METHODS.items():
            timetable, ms = timed(function, data)
            placed = len(timetable or [])
            score = penalty(data, timetable) if placed == required else "n/a"
            rows.append([name, method, placed, required, score, ms])
    save("results/solvers.csv", rows)

    data = load("data/feasible.json")
    original = csp_improved(data)
    rows = [["disruption", "method", "classes_moved", "penalty", "ms"]]
    for args in [("room", "R1"), ("room", "R2"), ("teacher", "T1", "Mon")]:
        new_data = disrupt(data, *args)
        methods = {"a_star": lambda: repair(new_data, original)[0],
                   "greedy_rebuild": lambda: greedy(new_data)[0]}
        for method, function in methods.items():
            timetable, ms = timed(function)
            complete = timetable and len(timetable) == len(original)
            rows.append([" ".join(args), method,
                         moved(original, timetable) if complete else "failed",
                         penalty(new_data, timetable) if complete else "n/a", ms])
    save("results/repair.csv", rows)