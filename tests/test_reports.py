import unittest
from decimal import Decimal

from inventory import reports
from inventory.models import Product
from inventory.registry import ProductRegistry
from inventory.stock import StockLedger


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.registry = ProductRegistry()
        self.registry.register(Product("ABC-0001", "Widget", "2.00", "parts"))
        self.registry.register(Product("ABC-0002", "Gadget", "10.00", "devices"))
        self.ledger = StockLedger()
        self.ledger.receive("main", "ABC-0001", 20)
        self.ledger.receive("main", "ABC-0002", 2)

    def test_category_summary(self):
        self.assertEquals(reports.category_summary(self.registry), {"devices": 1, "parts": 1})

    def test_low_stock(self):
        self.assertEquals(reports.low_stock(self.ledger, self.registry), ["ABC-0002"])

    def test_valuation(self):
        self.assertEquals(reports.valuation(self.ledger, self.registry), Decimal("60.00"))

    def test_flatten(self):
        self.assertEquals(reports.flatten({"a": {"b": 1, "c": {"d": 2}}}), {"a.b": 1, "a.c.d": 2})
