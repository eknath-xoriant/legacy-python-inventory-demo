import unittest
from decimal import Decimal

from inventory import pricing
from inventory.models import Order, Product


class PricingTests(unittest.TestCase):
    def test_tiers(self):
        self.assertEquals(pricing.tier_discount(5), Decimal("0"))
        self.assertEquals(pricing.tier_discount(10), Decimal("0.02"))
        self.assertEquals(pricing.tier_discount(150), Decimal("0.10"))

    def test_line_price_with_tax(self):
        self.assertEquals(pricing.line_price("10.00", 1), Decimal("12.00"))
        self.assertEquals(pricing.line_price("10.00", 1, "zero"), Decimal("10.00"))

    def test_rounding(self):
        self.assertAlmostEquals(float(pricing.line_price("0.333", 3, "zero")), 1.0, places=2)

    def test_unknown_band(self):
        self.assertRaises(KeyError, pricing.line_price, 1, 1, "luxury")

    def test_order_total(self):
        order = Order("O-1", "bob")
        order.add(Product("ABC-0001", "Widget", "5.00"), 10)
        self.assertEquals(pricing.order_total(order, "reduced"), Decimal("51.45"))
