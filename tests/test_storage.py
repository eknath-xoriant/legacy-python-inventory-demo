import os
import shutil
import tempfile
import unittest

from inventory.models import Product
from inventory.storage import JsonStorage


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_round_trip(self):
        storage = JsonStorage(os.path.join(self.tmp, "nested", "products.json"))
        storage.save([Product("ABC-0001", "Widget", "2.50", "parts", ["x"])])
        loaded = storage.load()
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0].tags, ["x"])

    def test_missing_file(self):
        self.assertEqual(JsonStorage(os.path.join(self.tmp, "none.json")).load(), [])
