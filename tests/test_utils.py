import contextlib
import io
import unittest

from src.__main__ import main
from src.calculations import mean, total
from src.date_utils import days_between, parse_date
from src.text_utils import normalize_space

class CalculationTests(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total([1, 2.5, -3]), 0.5)

    def test_empty(self):
        self.assertEqual(total([]), 0)

    def test_invalid(self):
        for value in [float("nan"), float("inf"), "3", True]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                total([value])

    def test_overflow(self):
        with self.assertRaises(ValueError):
            total([1e308, 1e308])

    def test_mean_positive(self):
        self.assertEqual(mean([10, 20, 30]), 20.0)
        self.assertIsInstance(mean([10, 20, 30]), float)

    def test_mean_negative(self):
        self.assertEqual(mean([-10, 10]), 0.0)
        self.assertEqual(mean([-5, -3]), -4.0)

    def test_mean_decimal(self):
        self.assertAlmostEqual(mean([1.5, 2.5]), 2.0)

    def test_mean_iterable(self):
        self.assertEqual(mean(n for n in [1, 2, 3]), 2.0)

    def test_mean_empty(self):
        with self.assertRaises(ValueError):
            mean([])

    def test_mean_invalid(self):
        for value in [float("nan"), float("inf"), -float("inf"), "3", True, None, 10**400]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                mean([value])
        with self.assertRaises(ValueError):
            mean(None)

    def test_mean_large_finite(self):
        self.assertEqual(mean([1e308, 1e308]), 1e308)

class TextTests(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(normalize_space("  친구와\t 함께 \n Git "), "친구와 함께 Git")

    def test_blank(self):
        self.assertEqual(normalize_space(" \t\n"), "")

    def test_invalid_type(self):
        with self.assertRaises(ValueError):
            normalize_space(None)

class DateTests(unittest.TestCase):
    def test_leap_year(self):
        self.assertEqual(days_between("2024-02-28", "2024-03-01"), 2)

    def test_reverse(self):
        self.assertEqual(days_between("2026-12-31", "2026-12-30"), -1)

    def test_same(self):
        self.assertEqual(days_between("2026-12-30", "2026-12-30"), 0)

    def test_invalid(self):
        for value in ["2026-02-29", "2026-13-01", "2026-1-01", "20261230", None]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_date(value)

class CLITests(unittest.TestCase):
    def run_command(self, args):
        result = io.StringIO()
        with contextlib.redirect_stdout(result):
            self.assertEqual(main(args), 0)
        return result.getvalue().strip()

    def test_sum(self):
        self.assertEqual(self.run_command(["sum", "10", "20", "30"]), "60.0")

    def test_normalize(self):
        self.assertEqual(self.run_command(["normalize", "  우리   팀  "]), "우리 팀")

    def test_days(self):
        self.assertEqual(self.run_command(["days", "2026-12-30", "2027-01-02"]), "3")

    def test_invalid_dates(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as caught:
            main(["days", "2026-02-30", "2026-03-01"])
        self.assertEqual(caught.exception.code, 2)

if __name__ == "__main__":
    unittest.main()
