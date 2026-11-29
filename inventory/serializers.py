"""Convert nested structures to JSON-friendly data."""
import collections
from decimal import Decimal


def to_plain(value):
    if hasattr(value, "to_dict"):
        return to_plain(value.to_dict())
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, collections.Mapping):
        return {str(k): to_plain(v) for k, v in value.items()}
    if isinstance(value, collections.Set):
        return sorted(to_plain(v) for v in value)
    if isinstance(value, collections.Sequence) and not isinstance(value, str):
        return [to_plain(v) for v in value]
    return value
