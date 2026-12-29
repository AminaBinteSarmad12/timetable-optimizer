import sys

from checker import check
from csp import domain, solve
from greedy import greedy
from loader import load


def penalty(data, timetable):
    """Lower is better."""
    avoid = same_day = gaps = 0
    seen, busy = set(), {}
    for e in timetable:
        course = data["courses"][e["course"]]
        if e["slot"] in data["teachers"][course["teacher"]]["avoid"]:
            avoid += 1
        if (e["course"], e["day"]) in seen:
            same_day += 1
        seen.add((e["course"], e["day"]))
        busy.setdefault((course["section"], e["day"]), []).append(e["slot"])
    for slots in busy.values():
        gaps += max(slots) - min(slots) + 1 - len(slots)
    return 3 * avoid + 2 * same_day + gaps


def improve(data, timetable):
    """Hill climbing: keep any valid single move that lowers the penalty."""
    best = list(timetable)
    improved = True
    while improved:
        improved = False
        for i, e in enumerate(best):
            for day, slot, room in domain(data, data["courses"][e["course"]]):
                move = {"course": e["course"], "day": day, "slot": slot, "room": room}
                new = best[:i] + [move] + best[i + 1:]
                if penalty(data, new) < penalty(data, best) and not check(data, new):
                    best, improved = new, True
    return best


if __name__ == "__main__":
    data = load(sys.argv[1])
    csp_result, _ = solve(data)
    if csp_result is None:
        print("No valid timetable exists")
    else:
        print("Greedy penalty:", penalty(data, greedy(data)[0]))
        print("CSP penalty:", penalty(data, csp_result))
        print("CSP + improvement:", penalty(data, improve(data, csp_result)))