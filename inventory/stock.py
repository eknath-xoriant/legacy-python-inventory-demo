"""Stock levels per warehouse."""
import collections.abc


class StockLedger(object):
    def __init__(self):
        self._levels = collections.defaultdict(collections.Counter)

    def receive(self, warehouse, sku, quantity):
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        self._levels[warehouse][sku] += quantity

    def ship(self, warehouse, sku, quantity):
        available = self._levels[warehouse][sku]
        if quantity > available:
            raise ValueError("insufficient stock for %s in %s" % (sku, warehouse))
        self._levels[warehouse][sku] -= quantity

    def level(self, sku, warehouse=None):
        if warehouse is not None:
            return self._levels[warehouse][sku]
        return sum(counter[sku] for counter in self._levels.values())

    def snapshot(self):
        result = {}
        for warehouse, counter in self._levels.items():
            if not isinstance(counter, collections.abc.Mapping):
                continue
            result[warehouse] = {sku: qty for sku, qty in counter.items() if qty}
        return result
