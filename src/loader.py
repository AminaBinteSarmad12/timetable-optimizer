import json
import sys


def load(path):
    try:
        with open(path) as f:
            data = json.load(f)
    except FileNotFoundError:
        raise ValueError(f"Data file not found: {path}")
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in {path}, line {e.lineno}")

    # Turn each list into a dictionary so we can look items up by id
    for key in ["rooms", "teachers", "sections", "courses"]:
        items = {item["id"]: item for item in data[key]}
        if len(items) != len(data[key]):
            raise ValueError(f"Duplicate id in {key}")
        data[key] = items

    # Every course must point to a real teacher and section
    for course in data["courses"].values():
        if course["teacher"] not in data["teachers"]:
            raise ValueError(f"Unknown teacher in {course['id']}")
        if course["section"] not in data["sections"]:
            raise ValueError(f"Unknown section in {course['id']}")

    return data


if __name__ == "__main__":
    data = load(sys.argv[1])
    total = sum(c["sessions"] for c in data["courses"].values())
    print(f"Loaded {len(data['courses'])} courses, {total} classes per week")
