"""
16 - Fibonacci Generator                              Easy | generators / yield
-------------------------------------------------------------------------------
Write a GENERATOR `fib_gen()` that yields Fibonacci numbers forever:
0, 1, 1, 2, 3, 5, 8, ...

Then write `first_n(gen, n)` that returns a list of the first n values from
any iterator (hint: itertools.islice, or a loop with next()).
"""
from __future__ import annotations


def fib_gen():
    # TODO (use yield)
    pass


def first_n(gen, n: int) -> list:
    # TODO
    pass


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    fib_gen, first_n = fn
    import types
    assert isinstance(fib_gen(), types.GeneratorType), "fib_gen should use yield"
    assert first_n(fib_gen(), 10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    assert first_n(fib_gen(), 0) == []
    assert first_n(iter("abc"), 2) == ["a", "b"]
    g = fib_gen()
    first_n(g, 5)
    assert next(g) == 5, "generator should resume where it left off"


if __name__ == "__main__":
    check((fib_gen, first_n))
    print("all tests passed")
