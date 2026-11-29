import unittest

from inventory.stock import StockLedger


class StockLedgerTests(unittest.TestCase):
    def setUp(self):
        self.ledger = StockLedger()
        self.ledger.receive("north", "ABC-0001", 10)
        self.ledger.receive("south", "ABC-0001", 5)

    def test_total_level(self):
        self.assertEquals(self.ledger.level("ABC-0001"), 15)

    def test_ship(self):
        self.ledger.ship("north", "ABC-0001", 4)
        self.assertEquals(self.ledger.level("ABC-0001", "north"), 6)

    def test_ship_too_much(self):
        with self.assertRaisesRegexp(ValueError, "insufficient"):
            self.ledger.ship("south", "ABC-0001", 99)

    def test_snapshot_skips_zero(self):
        self.ledger.ship("south", "ABC-0001", 5)
        self.assertEquals(self.ledger.snapshot(), {"north": {"ABC-0001": 10}, "south": {}})
