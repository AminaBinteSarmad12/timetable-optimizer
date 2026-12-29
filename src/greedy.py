import sys

from checker import check
from loader import load


def is_valid(data, timetable):
    # Ignore "Wrong number" errors because the timetable is still being built
    return all(e.startswith("Wrong number") for e in check(data, timetable))


def greedy(data):
    timetable, unplaced = [], []
    for course_id, course in data["courses"].items():
        for _ in range(course["sessions"]):
            options = (
                {"course": course_id, "room": room, "day": day, "slot": slot}
                for day in data["days"]
                for slot in data["slots"]
                for room in data["rooms"]
            )
            choice = next((o for o in options if is_valid(data, timetable + [o])), None)
            if choice:
                timetable.append(choice)
            else:
                unplaced.append(course_id)
    return timetable, unplaced


if __name__ == "__main__":
    data = load(sys.argv[1])
    timetable, unplaced = greedy(data)
    for e in timetable:
        print(e["day"], e["slot"], e["room"], e["course"])
    print(f"Placed: {len(timetable)}, unplaced: {unplaced}")