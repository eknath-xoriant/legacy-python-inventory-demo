import unittest

from inventory import validators


class ValidatorTests(unittest.TestCase):
    def test_sku(self):
        self.failUnless(validators.is_valid_sku("ABC-1234"))
        self.assertFalse(validators.is_valid_sku("abc-1234"))

    def test_ensure_list(self):
        self.assertEquals(validators.ensure_list(None), [])
        self.assertEquals(validators.ensure_list("a"), ["a"])
        self.assertEquals(validators.ensure_list((1, 2)), [1, 2])
        self.assertEquals(validators.ensure_list(5), [5])

    def test_is_sequence(self):
        self.assert_(validators.is_sequence([1]))
        self.assertFalse(validators.is_sequence("text"))

    def test_require_keys(self):
        self.assertTrue(validators.require_keys({"a": 1}, ["a"]))
        with self.assertRaisesRegexp(KeyError, "missing keys: b"):
            validators.require_keys({"a": 1}, ["a", "b"])

    def test_is_callable(self):
        self.assertTrue(validators.is_callable(len))
        self.assertFalse(validators.is_callable(3))
