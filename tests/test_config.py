import unittest

from inventory.config import ConfigStore


class ConfigStoreTests(unittest.TestCase):
    def setUp(self):
        self.store = ConfigStore({"region": "eu", "workers": "4"})

    def test_defaults(self):
        self.assertEquals(self.store["region"], "eu")

    def test_file_layer_overrides_defaults(self):
        self.store.load_json('{"region": "us"}')
        self.assertEquals(self.store["region"], "us")

    def test_overrides_win(self):
        self.store.load_json('{"region": "us"}')
        self.store["region"] = "apac"
        self.assertEquals(self.store["region"], "apac")

    def test_len_and_iter_are_unique(self):
        self.store.load_json('{"region": "us", "debug": true}')
        self.assertEquals(sorted(self.store), ["debug", "region", "workers"])
        self.assertEquals(len(self.store), 3)

    def test_get_int(self):
        self.assertEquals(self.store.get_int("workers"), 4)
        self.assertEquals(self.store.get_int("missing", 7), 7)

    def test_non_object_json_rejected(self):
        self.assertRaises(TypeError, self.store.load_json, "[1, 2]")

    def test_mapping_mixins(self):
        self.failUnless("region" in self.store)
        self.assertEquals(self.store.get("nope", "x"), "x")
