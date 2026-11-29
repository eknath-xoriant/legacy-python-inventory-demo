"""Domain objects."""
from collections import namedtuple
from decimal import Decimal

Money = namedtuple("Money", ["amount", "currency"])


class Product(object):
    def __init__(self, sku, name, price, category="general", tags=None):
        if not sku:
            raise ValueError("sku is required")
        self.sku = sku
        self.name = name
        self.price = Decimal(str(price))
        self.category = category
        self.tags = list(tags or [])

    def to_dict(self):
        return {
            "sku": self.sku,
            "name": self.name,
            "price": str(self.price),
            "category": self.category,
            "tags": list(self.tags),
        }

    def __eq__(self, other):
        return isinstance(other, Product) and self.sku == other.sku

    def __hash__(self):
        return hash(self.sku)

    def __repr__(self):
        return "Product(%r, %r, %s)" % (self.sku, self.name, self.price)


class OrderLine(object):
    def __init__(self, product, quantity):
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        self.product = product
        self.quantity = quantity

    @property
    def total(self):
        return self.product.price * self.quantity


class Order(object):
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.lines = []
        self.status = "open"

    def add(self, product, quantity=1):
        for line in self.lines:
            if line.product == product:
                line.quantity += quantity
                return line
        line = OrderLine(product, quantity)
        self.lines.append(line)
        return line

    @property
    def subtotal(self):
        return sum((line.total for line in self.lines), Decimal("0"))

    def close(self):
        if not self.lines:
            raise ValueError("cannot close an empty order")
        self.status = "closed"
