"""
15 - Write a Memoize Decorator                   Medium | decorators / closures
-------------------------------------------------------------------------------
Write a decorator `memoize` that caches a function's results by its
positional arguments, so repeat calls with the same args don't recompute.
The wrapped function should expose a `.calls` attribute counting how many
times the ORIGINAL function actually ran.

Example:
    @memoize
    def square(x): return x * x
    square(4); square(4); square(5)
    square.calls -> 2

Bonus: use functools.wraps so the wrapper keeps the original __name__.
(Don't just use functools.lru_cache — that's the point.)
"""
from __future__ import annotations


def memoize(func):
    # TODO
    pass


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    @fn
    def square(x):
        return x * x
    assert square(4) == 16 and square(4) == 16 and square(5) == 25
    assert square.calls == 2

    @fn
    def fib(n):
        return n if n < 2 else fib(n - 1) + fib(n - 2)
    assert fib(80) == 23416728348467685   # instant if memoized
    assert fib.calls == 81
    assert fib.__name__ == "fib", "use functools.wraps"


if __name__ == "__main__":
    check(memoize)
    print("all tests passed")
