import sys

from loader import load


def domain(data, course):
    """All (day, slot, room) choices allowed for one class."""
    teacher = data["teachers"][course["teacher"]]
    size = data["sections"][course["section"]]["size"]
    return [
        (day, slot, room_id)
        for day in data["days"] if day in teacher["days"]
        for slot in data["slots"] if slot in teacher["slots"]
        for room_id, room in data["rooms"].items()
        if room["type"] == course["type"] and room["capacity"] >= size
    ]


def clashes(data, c1, v1, c2, v2):
    if v1[:2] != v2[:2]:  # different day or slot
        return False
    a, b = data["courses"][c1], data["courses"][c2]
    return v1[2] == v2[2] or a["teacher"] == b["teacher"] or a["section"] == b["section"]


def solve(data):
    """Return (timetable or None, number of choices tried)."""
    variables = [(c, i) for c, course in data["courses"].items()
                 for i in range(course["sessions"])]
    domains = {v: domain(data, data["courses"][v[0]]) for v in variables}
    nodes = 0

    def backtrack(assigned, domains):
        nonlocal nodes
        if not domains:
            return assigned
        # MRV: pick the class with the fewest choices left
        var = min(domains, key=lambda v: len(domains[v]))
        for value in domains[var]:
            nodes += 1
            # Forward checking: remove choices that now clash
            rest = {
                other: [x for x in choices
                        if not clashes(data, var[0], value, other[0], x)]
                for other, choices in domains.items() if other != var
            }
            if all(rest.values()):
                result = backtrack({**assigned, var: value}, rest)
                if result is not None:
                    return result
        return None

    result = backtrack({}, domains)
    if result is None:
        return None, nodes
    timetable = [{"course": v[0], "day": d, "slot": s, "room": r}
                 for v, (d, s, r) in result.items()]
    return timetable, nodes


if __name__ == "__main__":
    timetable, nodes = solve(load(sys.argv[1]))
    if timetable is None:
        print("No valid timetable exists")
    else:
        for e in timetable:
            print(e["day"], e["slot"], e["room"], e["course"])
        print(f"Placed: {len(timetable)}")
    print(f"Choices tried: {nodes}")