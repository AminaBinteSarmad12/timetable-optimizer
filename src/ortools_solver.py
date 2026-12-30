import sys
import time

from ortools.sat.python import cp_model

from checker import check
from csp import domain
from loader import load
from score import penalty


def solve_ortools(data):
    """Return the lowest-penalty timetable, or None if none exists."""
    model = cp_model.CpModel()
    x = {}  # x[course, day, slot, room] is 1 if the class is there
    for c, course in data["courses"].items():
        for d, s, r in domain(data, course):
            x[c, d, s, r] = model.new_bool_var(f"{c}_{d}_{s}_{r}")

    # Each course gets its required number of classes
    for c, course in data["courses"].items():
        model.add(sum(v for k, v in x.items() if k[0] == c) == course["sessions"])

    costs = []
    for d in data["days"]:
        for s in data["slots"]:
            now = [(k, v) for k, v in x.items() if k[1] == d and k[2] == s]
            # A room, teacher or section holds at most one class at a time
            for r in data["rooms"]:
                model.add(sum(v for k, v in now if k[3] == r) <= 1)
            for field in ["teacher", "section"]:
                for name in data[field + "s"]:
                    model.add(sum(v for k, v in now
                                  if data["courses"][k[0]][field] == name) <= 1)

    # Penalty 3: class in a slot the teacher wants to avoid
    for (c, d, s, r), v in x.items():
        teacher = data["teachers"][data["courses"][c]["teacher"]]
        if s in teacher["avoid"]:
            costs.append(3 * v)

    # Penalty 2: same course more than once a day
    for c in data["courses"]:
        for d in data["days"]:
            extra = model.new_int_var(0, len(data["slots"]), f"extra_{c}_{d}")
            model.add(extra >= sum(v for k, v in x.items() if k[:2] == (c, d)) - 1)
            costs.append(2 * extra)

    # Penalty 1: free slot between two classes of a section
    slots = data["slots"]
    for name in data["sections"]:
        for d in data["days"]:
            busy = [sum(v for k, v in x.items()
                        if k[1] == d and k[2] == s
                        and data["courses"][k[0]]["section"] == name)
                    for s in slots]
            for i in range(1, len(slots) - 1):
                before = model.new_bool_var(f"before_{name}_{d}_{i}")
                after = model.new_bool_var(f"after_{name}_{d}_{i}")
                for b in busy[:i]:
                    model.add(before >= b)
                for b in busy[i + 1:]:
                    model.add(after >= b)
                gap = model.new_bool_var(f"gap_{name}_{d}_{i}")
                model.add(gap >= before + after - 1 - busy[i])
                costs.append(gap)

    model.minimize(sum(costs))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 30
    status = solver.solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None
    return [{"course": c, "day": d, "slot": s, "room": r}
            for (c, d, s, r), v in x.items() if solver.value(v)]


if __name__ == "__main__":
    data = load(sys.argv[1])
    start = time.perf_counter()
    timetable = solve_ortools(data)
    seconds = time.perf_counter() - start
    if timetable is None:
        print("No valid timetable found")
    else:
        print("Placed:", len(timetable))
        print("Rule violations:", len(check(data, timetable)))
        print("Penalty:", penalty(data, timetable))
    print(f"Time: {seconds:.3f} seconds")