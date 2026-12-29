import copy
import heapq
import sys
from itertools import count

from csp import clashes, domain, solve
from loader import load
from score import improve, penalty


def disrupt(data, kind, name, day=None):
    new = copy.deepcopy(data)
    if kind == "room":
        del new["rooms"][name]
    else:
        new["teachers"][name]["days"].remove(day)
    return new


def repair(data, timetable):
    """A* search. Returns (new timetable or None, states expanded)."""
    if solve(data)[0] is None:
        return None, 0
    names = [e["course"] for e in timetable]
    old = [(e["day"], e["slot"], e["room"]) for e in timetable]
    domains = [domain(data, data["courses"][c]) for c in names]
    # Classes whose current place is no longer allowed
    pending = frozenset(i for i, v in enumerate(old) if v not in domains[i])

    tie = count()
    queue = [(len(pending), next(tie), 0, {}, pending)]
    expanded = 0
    while queue:
        _, _, g, moved, pending = heapq.heappop(queue)
        if not pending:
            result = [moved.get(i, v) for i, v in enumerate(old)]
            return [{"course": c, "day": d, "slot": s, "room": r}
                    for c, (d, s, r) in zip(names, result)], expanded
        expanded += 1
        i = min(pending)
        for value in domains[i]:
            if any(clashes(data, names[i], value, names[j], v)
                   for j, v in moved.items()):
                continue
            # Unmoved classes that this choice pushes out
            displaced = {
                j for j in range(len(old))
                if j != i and j not in moved and j not in pending
                and clashes(data, names[i], value, names[j], old[j])
            }
            left = (pending - {i}) | displaced
            cost = g + 1
            heapq.heappush(queue, (cost + len(left), next(tie), cost,
                                   {**moved, i: value}, left))
    return None, expanded


if __name__ == "__main__":
    data = load(sys.argv[1])
    original = improve(data, solve(data)[0])
    new_data = disrupt(data, *sys.argv[2:])
    result, expanded = repair(new_data, original)
    if result is None:
        print("No repair exists")
    else:
        changes = [(a, b) for a, b in zip(original, result) if a != b]
        for a, b in changes:
            print(a["course"], ":", a["day"], a["slot"], a["room"],
                  "->", b["day"], b["slot"], b["room"])
        print("Classes moved:", len(changes))
        print("Penalty:", penalty(data, original), "->", penalty(new_data, result))
    print("States expanded:", expanded)