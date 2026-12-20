"""
08 - Group Words by Length                         Easy | defaultdict / sorting
-------------------------------------------------------------------------------
Group `words` by their length. Return a dict mapping length -> list of
words of that length, each list sorted alphabetically.

Example:
    Input:  ["cat", "a", "dog", "bird", "be"]
    Output: {1: ["a"], 2: ["be"], 3: ["cat", "dog"], 4: ["bird"]}
"""
from __future__ import annotations


def group_by_length(words: list[str]) -> dict[int, list[str]]:
    groups = {}
    for item in sorted(words):
        groups.setdefault(len(item), []).append(item)

    return groups


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    assert fn(["cat", "a", "dog", "bird", "be"]) == {1: ["a"], 2: ["be"], 3: ["cat", "dog"], 4: ["bird"]}
    assert fn([]) == {}
    assert fn(["zz", "aa", "mm"]) == {2: ["aa", "mm", "zz"]}
    assert dict(fn(["x"])) == {1: ["x"]}


if __name__ == "__main__":
    check(group_by_length)
    print("all tests passed")
