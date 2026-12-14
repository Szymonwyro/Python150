"""
19 - Rotate a List                                      Easy | slicing / modulo
-------------------------------------------------------------------------------
Rotate `nums` to the RIGHT by `k` steps and return the new list. `k` can
be larger than len(nums) or zero.

Example:
    Input:  nums = [1, 2, 3, 4, 5], k = 2
    Output: [4, 5, 1, 2, 3]
"""
from __future__ import annotations


def rotate(nums: list[int], k: int) -> list[int]:
    # TODO
    pass


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    assert fn([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    assert fn([1, 2, 3], 0) == [1, 2, 3]
    assert fn([1, 2, 3], 3) == [1, 2, 3]
    assert fn([1, 2, 3], 7) == [3, 1, 2]
    assert fn([], 4) == []


if __name__ == "__main__":
    check(rotate)
    print("all tests passed")
