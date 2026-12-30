import sys
import unittest

sys.path.insert(0, "src")
from checker import check
from csp import solve
from loader import load
from repair import disrupt, repair
from score import improve


class RepairTests(unittest.TestCase):
    def setUp(self):
        self.data = load("data/feasible.json")
        self.original = improve(self.data, solve(self.data)[0])

    def test_room_closure_gives_valid_timetable(self):
        new_data = disrupt(self.data, "room", "R1")
        result, _ = repair(new_data, self.original)
        self.assertEqual(check(new_data, result), [])

    def test_only_lab_closed_has_no_repair(self):
        result, _ = repair(disrupt(self.data, "room", "L1"), self.original)
        self.assertIsNone(result)

    def test_original_data_is_not_changed(self):
        disrupt(self.data, "room", "R1")
        self.assertIn("R1", self.data["rooms"])


if __name__ == "__main__":
    unittest.main()
