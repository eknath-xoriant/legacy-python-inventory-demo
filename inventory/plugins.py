"""Discount plugins: functions with 1 or 2 positional parameters."""
import inspect

_PLUGINS = {}


def register(name):
    def decorator(func):
        spec = inspect.getfullargspec(func)
        if len(spec.args) not in (1, 2):
            raise TypeError("plugin %s must take (amount) or (amount, context)" % name)
        _PLUGINS[name] = func
        return func

    return decorator


def run(name, amount, context=None):
    func = _PLUGINS[name]
    if len(inspect.getfullargspec(func).args) == 2:
        return func(amount, context or {})
    return func(amount)


def names():
    return sorted(_PLUGINS)


def clear():
    _PLUGINS.clear()
