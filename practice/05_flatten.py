"""
05 - Flatten Nested List                        Medium | recursion / isinstance
-------------------------------------------------------------------------------
Given a list that may contain integers or other (arbitrarily nested)
lists, return a flat list of all the integers in order.

Example:
    Input:  [1, [2, [3, 4], 5], [[6]], 7]
    Output: [1, 2, 3, 4, 5, 6, 7]

Stretch: write a generator version using `yield from`.
"""
from __future__ import annotations


def flatten(nested: list) -> list[int]:
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)

    return result


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    assert fn([1, [2, [3, 4], 5], [[6]], 7]) == [1, 2, 3, 4, 5, 6, 7]
    assert fn([]) == []
    assert fn([[[[]]]]) == []
    assert fn([1, 2, 3]) == [1, 2, 3]
    assert fn([[1], [], [2, [3, [4, [5]]]]]) == [1, 2, 3, 4, 5]


if __name__ == "__main__":
    check(flatten)
    print("all tests passed")
