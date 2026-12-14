"""
12 - Roman to Integer                                  Easy | dicts / lookahead
-------------------------------------------------------------------------------
Convert a Roman numeral (I, V, X, L, C, D, M) to an integer. A smaller
value before a larger one is subtracted (IV = 4, CM = 900).

Example:
    Input:  "MCMXCIV"
    Output: 1994
"""
from __future__ import annotations


def roman_to_int(s: str) -> int:
    # TODO
    pass


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    assert fn("III") == 3
    assert fn("IV") == 4
    assert fn("IX") == 9
    assert fn("LVIII") == 58
    assert fn("MCMXCIV") == 1994
    assert fn("MMMCMXCIX") == 3999


if __name__ == "__main__":
    check(roman_to_int)
    print("all tests passed")
