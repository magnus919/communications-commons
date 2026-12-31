import unittest
from scripts.runtime import estimate


class Budget(unittest.TestCase):
    def test_loss_and_missed_day(self):
        loads = [1 * .9 + 6 * .1, 2.5]
        result = estimate(80 * .75, loads, 20)
        self.assertEqual(result["average_watts"], 4)
        self.assertEqual(14 - result["estimated_hours"], 2)
        self.assertEqual((16 - result["estimated_hours"]) * result["average_watts"], 16)
