import unittest
from decimal import Decimal

from inventory import plugins


class PluginTests(unittest.TestCase):
    def setUp(self):
        plugins.clear()

        @plugins.register("ten_percent")
        def ten_percent(amount):
            return amount * Decimal("0.9")

        @plugins.register("loyalty")
        def loyalty(amount, context):
            return amount - context.get("points", 0)

    def test_names(self):
        self.assertEquals(plugins.names(), ["loyalty", "ten_percent"])

    def test_single_argument_plugin(self):
        self.assertEquals(plugins.run("ten_percent", Decimal("100")), Decimal("90.0"))

    def test_context_plugin(self):
        self.assertEquals(plugins.run("loyalty", 50, {"points": 5}), 45)

    def test_bad_signature_rejected(self):
        with self.assertRaisesRegexp(TypeError, "must take"):
            @plugins.register("broken")
            def broken():
                return 0
