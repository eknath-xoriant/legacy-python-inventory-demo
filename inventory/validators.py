"""Input validation helpers."""
import collections.abc
import re

_SKU = re.compile(r"^[A-Z]{3}-[0-9]{4}$")


def is_valid_sku(value):
    return isinstance(value, str) and bool(_SKU.match(value))


def ensure_list(value):
    """Wrap scalars in a list; keep sequences (but not strings) as lists."""
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, collections.abc.Iterable):
        return list(value)
    return [value]


def is_sequence(value):
    return isinstance(value, collections.abc.Sequence) and not isinstance(value, str)


def require_keys(mapping, keys):
    if not isinstance(mapping, collections.abc.Mapping):
        raise TypeError("expected a mapping")
    missing = [key for key in keys if key not in mapping]
    if missing:
        raise KeyError("missing keys: %s" % ", ".join(missing))
    return True


def is_callable(value):
    return isinstance(value, collections.abc.Callable)
