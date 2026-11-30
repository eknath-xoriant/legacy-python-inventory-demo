"""Functional helpers built on argument introspection."""
import inspect
from collections.abc import Callable


def arity(func):
    return len(inspect.getfullargspec(func).args)


def curry(func):
    needed = arity(func)

    def curried(*args):
        if len(args) >= needed:
            return func(*args[:needed])
        return lambda *more: curried(*(args + more))

    return curried


def compose(*funcs):
    for func in funcs:
        if not isinstance(func, Callable):
            raise TypeError("compose() arguments must be callable")

    def composed(value):
        for func in reversed(funcs):
            value = func(value)
        return value

    return composed
