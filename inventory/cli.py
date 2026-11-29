"""Command line entry point."""
import argparse
import json

from inventory.models import Product
from inventory.registry import ProductRegistry
from inventory.reports import category_summary


def build_demo_registry():
    registry = ProductRegistry()
    registry.register(Product("ABC-0001", "Widget", "2.50", "parts"))
    registry.register(Product("ABC-0002", "Gadget", "12.00", "devices"))
    registry.register(Product("ABC-0003", "Bolt", "0.10", "parts"))
    return registry


def main(argv=None):
    parser = argparse.ArgumentParser(prog="inventory")
    parser.add_argument("command", choices=["report"])
    args = parser.parse_args(argv)
    if args.command == "report":
        print(json.dumps(category_summary(build_demo_registry()), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
