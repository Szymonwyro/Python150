"""
04 - FizzBuzz (one-liner challenge)                  Easy | list comprehensions
-------------------------------------------------------------------------------
Return a list of strings for 1..n: "Fizz" for multiples of 3, "Buzz" for
multiples of 5, "FizzBuzz" for both, otherwise the number as a string.

Example:
    Input:  n = 5
    Output: ["1", "2", "Fizz", "4", "Buzz"]

Stretch: do it as a single list comprehension.
"""
from __future__ import annotations


def fizzbuzz(n: int) -> list[str]:
    # TODO
    pass


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    assert fn(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert fn(15)[-1] == "FizzBuzz"
    assert fn(15)[8] == "Fizz" and fn(15)[9] == "Buzz"
    assert fn(0) == []
    assert len(fn(100)) == 100


if __name__ == "__main__":
    check(fizzbuzz)
    print("all tests passed")
