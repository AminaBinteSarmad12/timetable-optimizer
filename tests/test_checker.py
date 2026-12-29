import sys
import unittest

sys.path.insert(0, "src")
from checker import check
from loader import load


def entry(course, room, day="Mon", slot=2):
    return {"course": course, "room": room, "day": day, "slot": slot}


class CheckerTests(unittest.TestCase):
    def setUp(self):
        self.data = load("data/feasible.json")

    def assert_error(self, timetable, text):
        errors = check(self.data, timetable)
        self.assertTrue(any(text in e for e in errors), errors)

    def test_teacher_clash(self):
        self.assert_error([entry("PF-A", "R1"), entry("PF-B", "R2")], "Teacher clash")

    def test_room_clash(self):
        self.assert_error([entry("PF-A", "R1"), entry("CAL-C", "R1")], "Room clash")

    def test_section_clash(self):
        self.assert_error([entry("PF-A", "R1"), entry("CAL-A", "R3")], "Section clash")

    def test_room_too_small(self):
        self.assert_error([entry("PF-A", "R2")], "Room too small")

    def test_wrong_room_type(self):
        self.assert_error([entry("PF-A", "L1")], "Wrong room type")

    def test_teacher_unavailable(self):
        self.assert_error([entry("PF-A", "R1", day="Fri")], "Teacher unavailable")

    def test_missing_classes(self):
        self.assert_error([], "Wrong number of classes")


if __name__ == "__main__":
    unittest.main()