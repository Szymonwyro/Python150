"""
07 - Merge & Sum Dicts                                 Easy | dicts / iteration
-------------------------------------------------------------------------------
Given a list of dicts mapping str -> int, return ONE dict where each key's
value is the sum of its values across all dicts. Don't mutate the inputs.

Example:
    Input:  [{"a": 1, "b": 2}, {"b": 3, "c": 4}]
    Output: {"a": 1, "b": 5, "c": 4}
"""
from __future__ import annotations


def merge_sum(dicts: list[dict[str, int]]) -> dict[str, int]:
    result = {}
    for d in dicts:
        for key, value in d.items():
            result[key] = result.get(key, 0) + value

    return result

# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    d1 = {"a": 1, "b": 2}
    assert fn([d1, {"b": 3, "c": 4}]) == {"a": 1, "b": 5, "c": 4}
    assert d1 == {"a": 1, "b": 2}, "don't mutate the input!"
    assert fn([]) == {}
    assert fn([{"x": 5}]) == {"x": 5}
    assert fn([{"x": 1}, {"x": -1}, {"y": 0}]) == {"x": 0, "y": 0}


if __name__ == "__main__":
    check(merge_sum)
    print("all tests passed")
