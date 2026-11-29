import unittest

from inventory.events import EventBus


class EventBusTests(unittest.TestCase):
    def test_publish_with_and_without_payload(self):
        bus = EventBus()
        bus.subscribe("stock.low", lambda payload: "got %s" % payload)
        bus.subscribe("stock.low", lambda: "ping")
        self.assertEquals(bus.publish("stock.low", "ABC-0001"), ["got ABC-0001", "ping"])

    def test_count(self):
        bus = EventBus()
        bus.subscribe("x", lambda: None)
        self.assertEquals(bus.count("x"), 1)
        self.assertEquals(bus.count("y"), 0)

    def test_non_callable_rejected(self):
        self.assertRaises(TypeError, EventBus().subscribe, "x", 42)
