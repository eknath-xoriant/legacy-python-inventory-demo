"""Product registry with category indexing."""
from collections import OrderedDict, defaultdict
from collections.abc import Mapping


class ProductRegistry(Mapping):
    def __init__(self):
        self._products = OrderedDict()
        self._by_category = defaultdict(list)

    def register(self, product):
        if product.sku in self._products:
            raise KeyError("duplicate sku: %s" % product.sku)
        self._products[product.sku] = product
        self._by_category[product.category].append(product.sku)
        return product

    def in_category(self, category):
        return [self._products[sku] for sku in self._by_category.get(category, [])]

    def categories(self):
        return sorted(self._by_category)

    def __getitem__(self, sku):
        return self._products[sku]

    def __iter__(self):
        return iter(self._products)

    def __len__(self):
        return len(self._products)
