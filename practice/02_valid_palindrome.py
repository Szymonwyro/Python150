"""
02 - Valid Palindrome                              Easy | strings / str methods
-------------------------------------------------------------------------------
Return True if `s` reads the same forwards and backwards after lowercasing
it and removing every non-alphanumeric character.

Example:
    Input:  s = "A man, a plan, a canal: Panama"
    Output: True
"""
from __future__ import annotations


def is_palindrome(s: str) -> bool:
    cleaned = "".join(char for char in s if char.isalnum())
    reversed = cleaned[::-1]
    if cleaned.lower() == reversed.lower():
        return True
    else:
        return False


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    assert fn("A man, a plan, a canal: Panama") is True
    assert fn("race a car") is False
    assert fn(" ") is True
    assert fn("0P") is False
    assert fn("No 'x' in Nixon") is True


if __name__ == "__main__":
    check(is_palindrome)
    print("all tests passed")
