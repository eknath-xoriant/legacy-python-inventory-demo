import unittest
from decimal import Decimal

from inventory.models import Product
from inventory.serializers import to_plain


class SerializerTests(unittest.TestCase):
    def test_nested(self):
        data = {"a": [Decimal("1.5"), {"b": {3, 1, 2}}]}
        self.assertEquals(to_plain(data), {"a": ["1.5", {"b": [1, 2, 3]}]})

    def test_objects_with_to_dict(self):
        self.assertEquals(to_plain(Product("ABC-0001", "W", 1))["sku"], "ABC-0001")

    def test_strings_are_scalars(self):
        self.assertEquals(to_plain("text"), "text")
