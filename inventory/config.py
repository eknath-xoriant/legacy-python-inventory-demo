"""Layered configuration store (defaults < file < overrides)."""
import collections.abc
import json


class ConfigStore(collections.abc.MutableMapping):
    """A dict-like view over several configuration layers."""

    def __init__(self, defaults=None):
        self._layers = [dict(defaults or {}), {}, {}]

    def load_json(self, text):
        data = json.loads(text)
        if not isinstance(data, collections.abc.Mapping):
            raise TypeError("configuration must be a JSON object")
        self._layers[1].update(data)

    def __getitem__(self, key):
        for layer in reversed(self._layers):
            if key in layer:
                return layer[key]
        raise KeyError(key)

    def __setitem__(self, key, value):
        self._layers[2][key] = value

    def __delitem__(self, key):
        if key not in self._layers[2]:
            raise KeyError(key)
        del self._layers[2][key]

    def __iter__(self):
        seen = set()
        for layer in reversed(self._layers):
            for key in layer:
                if key not in seen:
                    seen.add(key)
                    yield key

    def __len__(self):
        return sum(1 for _ in self)

    def get_int(self, key, default=0):
        try:
            return int(self[key])
        except (KeyError, ValueError):
            return default
