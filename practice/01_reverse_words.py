"""
01 - Reverse Words                                Easy | strings / split & join
-------------------------------------------------------------------------------
Given a string `s`, return the words in reverse order, joined by a single
space. Words are separated by one or more spaces; ignore leading/trailing
spaces.

Example:
    Input:  s = "  the sky   is blue "
    Output: "blue is sky the"
"""
from __future__ import annotations


def reverse_words(s: str) -> str:
    words = " ".join(s.split()[::-1])
    return words


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    assert fn("the sky is blue") == "blue is sky the"
    assert fn("  hello world  ") == "world hello"
    assert fn("a good   example") == "example good a"
    assert fn("one") == "one"
    assert fn("   ") == ""


if __name__ == "__main__":
    check(reverse_words)
    print("all tests passed")
