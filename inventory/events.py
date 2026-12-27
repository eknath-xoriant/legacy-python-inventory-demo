"""Synchronous event bus."""
import collections.abc
import inspect


class EventBus(object):
    def __init__(self):
        self._handlers = collections.defaultdict(list)

    def subscribe(self, event, handler):
        if not isinstance(handler, collections.abc.Callable):
            raise TypeError("handler must be callable")
        self._handlers[event].append(handler)

    def publish(self, event, payload=None):
        results = []
        for handler in self._handlers.get(event, []):
            arity = len(inspect.getfullargspec(handler).args)
            results.append(handler(payload) if arity else handler())
        return results

    def count(self, event):
        return len(self._handlers.get(event, []))
