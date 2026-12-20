import os
import sys
import unittest
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from modules.calculator import daily_average


class TestDailyAverage(unittest.TestCase):
    def test_single_day(self):
        records = [(datetime(2026, 12, 1, 8, 0, 0), 20.0),
                   (datetime(2026, 12, 1, 12, 0, 0), 30.0)]
        result = daily_average(records)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["average"], 25.0)
        self.assertEqual(result[0]["minimum"], 20.0)
        self.assertEqual(result[0]["maximum"], 30.0)

    def test_two_days(self):
        records = [(datetime(2026, 12, 1, 9, 0, 0), 20.0),
                   (datetime(2026, 12, 2, 9, 0, 0), 30.0)]
        result = daily_average(records)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[1]["average"], 30.0)

    def test_empty(self):
        self.assertEqual(daily_average([]), [])


if __name__ == "__main__":
    unittest.main()
