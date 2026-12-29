def check(data, timetable):
    """Return a list of broken hard rules. An empty list means valid."""
    errors = []
    used = set()
    count = {course_id: 0 for course_id in data["courses"]}

    for entry in timetable:
        course = data["courses"][entry["course"]]
        room = data["rooms"][entry["room"]]
        teacher = data["teachers"][course["teacher"]]
        section = data["sections"][course["section"]]
        day, slot = entry["day"], entry["slot"]
        name = f"{course['id']} on {day} slot {slot}"
        count[course["id"]] += 1

        if day not in teacher["days"] or slot not in teacher["slots"]:
            errors.append(f"Teacher unavailable: {name}")
        if room["type"] != course["type"]:
            errors.append(f"Wrong room type: {name}")
        if room["capacity"] < section["size"]:
            errors.append(f"Room too small: {name}")

        # A teacher, room or section can be used only once per time slot
        for kind, item in [("Teacher", teacher), ("Room", room), ("Section", section)]:
            key = (kind, item["id"], day, slot)
            if key in used:
                errors.append(f"{kind} clash: {name}")
            used.add(key)

    for course_id, course in data["courses"].items():
        if count[course_id] != course["sessions"]:
            errors.append(f"Wrong number of classes: {course_id}")

    return errors