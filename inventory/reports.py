"""Reporting over the registry and stock ledger."""
from collections import Counter
from collections.abc import Mapping


def category_summary(registry):
    counts = Counter(product.category for product in registry.values())
    return dict(sorted(counts.items()))


def low_stock(ledger, registry, threshold=5):
    return [sku for sku in registry if ledger.level(sku) < threshold]


def valuation(ledger, registry):
    total = 0
    for sku, product in registry.items():
        total += product.price * ledger.level(sku)
    return total


def flatten(report, prefix=""):
    rows = {}
    for key, value in report.items():
        name = prefix + str(key)
        if isinstance(value, Mapping):
            rows.update(flatten(value, name + "."))
        else:
            rows[name] = value
    return rows
