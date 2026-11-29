"""JSON file persistence for products."""
import json
import os

from inventory.models import Product


class JsonStorage(object):
    def __init__(self, path):
        self.path = path

    def save(self, products):
        data = [product.to_dict() for product in products]
        directory = os.path.dirname(self.path)
        if directory and not os.path.isdir(directory):
            os.makedirs(directory)
        with open(self.path, "w") as handle:
            json.dump(data, handle, indent=2, sort_keys=True)

    def load(self):
        if not os.path.exists(self.path):
            return []
        with open(self.path) as handle:
            data = json.load(handle)
        return [
            Product(d["sku"], d["name"], d["price"], d.get("category", "general"), d.get("tags"))
            for d in data
        ]
