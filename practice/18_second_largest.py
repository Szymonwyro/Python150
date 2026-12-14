"""
18 - Second Largest Unique                            Easy | sets / single pass
-------------------------------------------------------------------------------
Return the second largest DISTINCT value in `nums`, or None if there
isn't one.

Example:
    Input:  [4, 1, 4, 3]
    Output: 3

Stretch: do it in one pass without sorting.
"""
from __future__ import annotations


def second_largest(nums: list[int]) -> int | None:
    # TODO
    pass


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    assert fn([4, 1, 4, 3]) == 3
    assert fn([1, 2]) == 1
    assert fn([5, 5, 5]) is None
    assert fn([]) is None
    assert fn([-1, -2, -3]) == -2
    assert fn([10]) is None


if __name__ == "__main__":
    check(second_largest)
    print("all tests passed")
