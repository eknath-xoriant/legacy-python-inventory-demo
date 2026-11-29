import unittest

from inventory.cache import LRUCache


class LRUCacheTests(unittest.TestCase):
    def test_eviction_order(self):
        cache = LRUCache(2)
        cache["a"] = 1
        cache["b"] = 2
        cache["a"]
        cache["c"] = 3
        self.assertEquals(sorted(cache), ["a", "c"])

    def test_hit_and_miss_counters(self):
        cache = LRUCache(2)
        cache["a"] = 1
        cache["a"]
        self.assertRaises(KeyError, lambda: cache["zzz"])
        self.assertEquals((cache.hits, cache.misses), (1, 1))

    def test_invalid_capacity(self):
        self.assertRaises(ValueError, LRUCache, 0)

    def test_update_and_pop_from_mixin(self):
        cache = LRUCache(5)
        cache.update({"x": 1, "y": 2})
        self.assertEquals(cache.pop("x"), 1)
        self.assertEquals(len(cache), 1)
