import unittest
from datetime import date

from fefo_picker import Warehouse


class TestFefoPicker(unittest.TestCase):
    def setUp(self):
        self.wh = Warehouse()
        self.wh.add_batch("MILK-1L", "B102", 50, date(2027, 1, 20))
        self.wh.add_batch("MILK-1L", "B101", 30, date(2027, 1, 5))
        self.wh.add_batch("MILK-1L", "B100", 10, date(2026, 12, 1))

    def test_picks_earliest_expiry_first(self):
        order = self.wh.reserve("MILK-1L", 40, today=date(2026, 12, 20))
        self.assertEqual(order.picks, [("B101", 30), ("B102", 10)])

    def test_expired_batch_is_skipped(self):
        order = self.wh.reserve("MILK-1L", 80, today=date(2026, 12, 20))
        self.assertNotIn("B100", [p[0] for p in order.picks])

    def test_not_enough_stock(self):
        with self.assertRaises(ValueError):
            self.wh.reserve("MILK-1L", 200, today=date(2026, 12, 20))

    def test_release_gives_stock_back(self):
        order = self.wh.reserve("MILK-1L", 30, today=date(2026, 12, 20))
        self.wh.release(order)
        again = self.wh.reserve("MILK-1L", 30, today=date(2026, 12, 20))
        self.assertEqual(again.picks, [("B101", 30)])

    def test_confirm_deducts_once(self):
        order = self.wh.reserve("MILK-1L", 30, today=date(2026, 12, 20))
        self.wh.confirm_pick(order)
        with self.assertRaises(ValueError):
            self.wh.confirm_pick(order)


if __name__ == "__main__":
    unittest.main()
