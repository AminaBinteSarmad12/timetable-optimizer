import sys
from datetime import date, datetime, time, timedelta, timezone

from csp import solve
from loader import load
from score import improve

MONDAY = date(2027, 1, 4)  # first teaching week
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]


def to_ics(timetable):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//timetable-optimizer//EN"]
    for n, e in enumerate(timetable):
        day = MONDAY + timedelta(days=DAYS.index(e["day"]))
        # Slot 1 starts at 09:00 and each slot lasts one hour
        start = datetime.combine(day, time(8 + e["slot"]))
        end = start + timedelta(hours=1)
        lines += ["BEGIN:VEVENT",
                  f"UID:class-{n}@timetable-optimizer",
                  f"DTSTAMP:{stamp}",
                  f"DTSTART:{start:%Y%m%dT%H%M%S}",
                  f"DTEND:{end:%Y%m%dT%H%M%S}",
                  f"SUMMARY:{e['course']}",
                  f"LOCATION:{e['room']}",
                  "END:VEVENT"]
    lines.append("END:VCALENDAR")
    return "\r\n".join(lines) + "\r\n"


if __name__ == "__main__":
    data = load(sys.argv[1])
    timetable, _ = solve(data)
    if timetable is None:
        print("No valid timetable exists")
    else:
        with open("timetable.ics", "w", newline="") as f:
            f.write(to_ics(improve(data, timetable)))
        print("Saved timetable.ics")