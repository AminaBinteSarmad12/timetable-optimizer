import sys
import unittest

sys.path.insert(0, "src")
from checker import check
from loader import load
from ortools_solver import solve_ortools


class OrToolsTests(unittest.TestCase):
    def test_feasible(self):
        data = load("data/feasible.json")
        self.assertEqual(check(data, solve_ortools(data)), [])

    def test_impossible(self):
        self.assertIsNone(solve_ortools(load("data/impossible.json")))


if __name__ == "__main__":
    unittest.main()
