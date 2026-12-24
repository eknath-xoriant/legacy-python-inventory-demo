import unittest

from inventory.models import Product
from inventory.registry import ProductRegistry


class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.registry = ProductRegistry()
        self.registry.register(Product("ABC-0001", "Widget", 1, "parts"))
        self.registry.register(Product("ABC-0002", "Gadget", 2, "devices"))
        self.registry.register(Product("ABC-0003", "Bolt", 3, "parts"))

    def test_lookup(self):
        self.assertEqual(self.registry["ABC-0002"].name, "Gadget")

    def test_duplicate_rejected(self):
        with self.assertRaisesRegex(KeyError, "duplicate"):
            self.registry.register(Product("ABC-0001", "Again", 1))

    def test_category_index(self):
        self.assertEqual([p.sku for p in self.registry.in_category("parts")], ["ABC-0001", "ABC-0003"])
        self.assertEqual(self.registry.categories(), ["devices", "parts"])

    def test_mapping_protocol(self):
        self.assertEqual(len(self.registry), 3)
        self.assertTrue("ABC-0003" in self.registry)
        self.assertEqual(list(self.registry.keys())[0], "ABC-0001")
