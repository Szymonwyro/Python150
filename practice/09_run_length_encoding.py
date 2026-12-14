"""
09 - Run-Length Encoding                           Medium | strings / iteration
-------------------------------------------------------------------------------
Implement both directions of run-length encoding.

    encode("aaabccdddd") -> "3a1b2c4d"
    decode("3a1b2c4d")   -> "aaabccdddd"

Counts can be more than one digit (e.g. "12x"). Input to encode is letters
only. decode(encode(s)) == s must always hold.

Hint: itertools.groupby is worth knowing about.
"""
from __future__ import annotations


def encode(s: str) -> str:
    # TODO
    pass


def decode(s: str) -> str:
    # TODO
    pass


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    encode, decode = fn
    assert encode("aaabccdddd") == "3a1b2c4d"
    assert encode("") == ""
    assert encode("a") == "1a"
    assert encode("x" * 12) == "12x"
    assert decode("3a1b2c4d") == "aaabccdddd"
    assert decode("12x1y") == "x" * 12 + "y"
    for s in ["hello", "zzzzzzzzzzzzzzzab", "abc"]:
        assert decode(encode(s)) == s


if __name__ == "__main__":
    check((encode, decode))
    print("all tests passed")
