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
    values = {'I' : 1,
              'V' : 5,
              'X' : 10,
              'L' : 50,
              'C' : 100,
              'D' : 500,
              'M' : 1000}
    sum = 0
    index = 0
    while index <= len(s) - 1:

        if index + 1 < len(s) and values[s[index]] < values[s[index + 1]]:
            sum += values[s[index+1]] - values[s[index]]
            index += 2
        else:
            sum += values[s[index]]
            index += 1

    return sum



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
