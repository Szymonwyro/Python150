"""
11 - Transpose a Matrix                                  Easy | zip / unpacking
-------------------------------------------------------------------------------
Return the transpose of a (possibly non-square) matrix: rows become
columns. Return a list of lists, not tuples.

Example:
    Input:  [[1, 2, 3],
             [4, 5, 6]]
    Output: [[1, 4],
             [2, 5],
             [3, 6]]

Stretch: one line using zip(*matrix).
"""
from __future__ import annotations


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    transposed_lists = [list(row) for row in zip(*matrix)]
    return transposed_lists


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    assert fn([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert fn([[1]]) == [[1]]
    assert fn([[1, 2], [3, 4]]) == [[1, 3], [2, 4]]
    assert fn([[1, 2, 3]]) == [[1], [2], [3]]
    assert fn([]) == []


if __name__ == "__main__":
    check(transpose)
    print("all tests passed")
