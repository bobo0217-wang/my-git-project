import unittest

from run_pace import (HALF_MARATHON_KM, format_time, pace_per_km, parse_time,
                      predict_time, split_times)


class RunPaceTests(unittest.TestCase):
    def test_pace(self):
        self.assertEqual(pace_per_km(10, 4200), 420)

    def test_predict_half_marathon(self):
        pace = pace_per_km(10, 4200)
        self.assertEqual(format_time(predict_time(pace, HALF_MARATHON_KM)), "2:27:41")

    def test_last_split_is_finish_line(self):
        self.assertEqual(split_times(420, 12), [(5, 2100), (10, 4200), (12, 5040)])

    def test_parse_time(self):
        self.assertEqual(parse_time("1:10:00"), 4200)
        self.assertEqual(parse_time("28:30"), 1710)

    def test_bad_input(self):
        for text in ("abc", "70", "1:75:00"):
            with self.assertRaises(ValueError):
                parse_time(text)
        with self.assertRaises(ValueError):
            pace_per_km(0, 4200)


if __name__ == "__main__":
    unittest.main()
