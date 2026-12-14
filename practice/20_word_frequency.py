"""
20 - Top-K Frequent Words                            Medium | sorting with key=
-------------------------------------------------------------------------------
Return the `k` most frequent words in `text` (case-insensitive, ignore
punctuation .,!?;:). Sort by frequency descending; break ties
alphabetically. Return lowercase words.

Example:
    Input:  text = "The cat and the hat. The END, and done!", k = 2
    Output: ["the", "and"]

Practise: sorted(..., key=lambda kv: (-kv[1], kv[0]))
"""
from __future__ import annotations


def top_k_words(text: str, k: int) -> list[str]:
    # TODO
    pass


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    assert fn("The cat and the hat. The END, and done!", 2) == ["the", "and"]
    assert fn("b a c b a", 2) == ["a", "b"]
    assert fn("one", 3) == ["one"]
    assert fn("", 1) == []
    assert fn("Hi! hi? HI. yo", 1) == ["hi"]


if __name__ == "__main__":
    check(top_k_words)
    print("all tests passed")
