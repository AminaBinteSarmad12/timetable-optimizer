import sys
import unittest

sys.path.insert(0, "src")
from checker import check
from csp import solve
from loader import load


class CSPTests(unittest.TestCase):
    def test_feasible(self):
        data = load("data/feasible.json")
        timetable, _ = solve(data)
        self.assertEqual(check(data, timetable), [])

    def test_impossible(self):
        timetable, _ = solve(load("data/impossible.json"))
        self.assertIsNone(timetable)


if __name__ == "__main__":
    unittest.main()