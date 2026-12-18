"""
06 - Chunk a List                                   Easy | slicing / range step
-------------------------------------------------------------------------------
Split `items` into consecutive chunks of size `size`. The last chunk may
be shorter.

Example:
    Input:  items = [1, 2, 3, 4, 5], size = 2
    Output: [[1, 2], [3, 4], [5]]
"""
from __future__ import annotations


def chunk(items: list, size: int) -> list[list]:
    result = []
    for i in range(0, len(items), size):
        result.append(items[i:i+size])
        
    return result

# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    assert fn([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert fn([1, 2, 3], 3) == [[1, 2, 3]]
    assert fn([1, 2, 3], 5) == [[1, 2, 3]]
    assert fn([], 4) == []
    assert fn(list("abcdef"), 1) == [["a"], ["b"], ["c"], ["d"], ["e"], ["f"]]


if __name__ == "__main__":
    check(chunk)
    print("all tests passed")
