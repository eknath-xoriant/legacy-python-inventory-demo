import unittest
from decimal import Decimal

from inventory.models import Order, Product


class ProductTests(unittest.TestCase):
    def test_price_is_decimal(self):
        self.assertEqual(Product("ABC-0001", "Widget", 2.5).price, Decimal("2.5"))

    def test_sku_required(self):
        with self.assertRaisesRegex(ValueError, "sku is required"):
            Product("", "x", 1)

    def test_equality_by_sku(self):
        self.assertEqual(Product("ABC-0001", "a", 1), Product("ABC-0001", "b", 2))
        self.assertNotEqual(Product("ABC-0001", "a", 1), Product("ABC-0002", "a", 1))

    def test_to_dict(self):
        data = Product("ABC-0001", "Widget", "2.50", tags=["x"]).to_dict()
        self.assertEqual(data["price"], "2.50")
        self.assertEqual(data["tags"], ["x"])


class OrderTests(unittest.TestCase):
    def setUp(self):
        self.widget = Product("ABC-0001", "Widget", "2.50")
        self.order = Order("O-1", "alice")

    def test_add_merges_lines(self):
        self.order.add(self.widget, 2)
        self.order.add(self.widget, 3)
        self.assertEqual(len(self.order.lines), 1)
        self.assertEqual(self.order.lines[0].quantity, 5)

    def test_subtotal(self):
        self.order.add(self.widget, 4)
        self.assertEqual(self.order.subtotal, Decimal("10.00"))

    def test_close_empty_order_fails(self):
        self.assertRaises(ValueError, self.order.close)

    def test_close(self):
        self.order.add(self.widget)
        self.order.close()
        self.assertEqual(self.order.status, "closed")
