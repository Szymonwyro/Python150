"""
03 - Most Common Character                              Easy | dicts / counting
-------------------------------------------------------------------------------
Return the character that appears most often in `s`. If there's a tie,
return the one that appears FIRST in `s`. Return "" for an empty string.

Example:
    Input:  s = "abracadabra"
    Output: "a"

Try it twice: once with a plain dict, once with collections.Counter.
"""
from __future__ import annotations


def most_common_char(s: str) -> str:
    seen = {}
    if s =="":
        return ""
    else:
        for char in s:
            seen[char] = seen.get(char, 0) + 1
        return max(seen, key=seen.get)


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    assert fn("abracadabra") == "a"
    assert fn("bbaa") == "b"
    assert fn("abcabcc") == "c"
    assert fn("z") == "z"
    assert fn("") == ""


if __name__ == "__main__":
    check(most_common_char)
    print("all tests passed")
