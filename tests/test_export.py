import sys
import unittest

sys.path.insert(0, "src")
from csp import solve
from export_ics import to_ics
from loader import load


class ExportTests(unittest.TestCase):
    def test_one_event_per_class(self):
        timetable, _ = solve(load("data/feasible.json"))
        self.assertEqual(to_ics(timetable).count("BEGIN:VEVENT"), 14)


if __name__ == "__main__":
    unittest.main()