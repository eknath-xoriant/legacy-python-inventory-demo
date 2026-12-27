import datetime
import unittest

from inventory.timeutils import days_between, iso_timestamp
from inventory.utils.functional import arity, compose, curry
from inventory.utils.text import slugify, title_case, truncate


class TextTests(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_truncate(self):
        self.assertEqual(truncate("abcdefghij", 6), "abc...")
        self.assertEqual(truncate("abc", 6), "abc")

    def test_title_case(self):
        self.assertRegex(title_case("blue widget"), "^Blue Widget$")


class FunctionalTests(unittest.TestCase):
    def test_arity(self):
        self.assertEqual(arity(lambda a, b, c: None), 3)

    def test_curry(self):
        add3 = curry(lambda a, b, c: a + b + c)
        self.assertEqual(add3(1)(2)(3), 6)
        self.assertEqual(add3(1, 2)(3), 6)

    def test_compose(self):
        self.assertEqual(compose(str, abs)(-5), "5")
        self.assertRaises(TypeError, compose, 1)


class TimeTests(unittest.TestCase):
    def test_iso_timestamp(self):
        moment = datetime.datetime(2020, 1, 2, 3, 4, 5, 678)
        self.assertEqual(iso_timestamp(moment), "2020-01-02T03:04:05Z")

    def test_days_between(self):
        self.assertEqual(
            days_between(datetime.datetime(2020, 1, 1), datetime.datetime(2020, 3, 1)), 60
        )
