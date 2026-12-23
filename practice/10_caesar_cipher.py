"""
10 - Caesar Cipher                                    Easy | ord / chr / modulo
-------------------------------------------------------------------------------
Shift every letter in `text` forward by `k` places in the alphabet,
wrapping around (z -> a). Keep case. Leave non-letters unchanged. `k` may be
negative or larger than 26.

Example:
    Input:  text = "Hello, World!", k = 3
    Output: "Khoor, Zruog!"
"""
from __future__ import annotations


def caesar(text: str, k: int) -> str:

    result = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + k) % 26 + base
            result += chr(shifted)

        else:
            result += char

    return result


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    assert fn("Hello, World!", 3) == "Khoor, Zruog!"
    assert fn("xyz", 3) == "abc"
    assert fn("abc", -1) == "zab"
    assert fn("abc", 52) == "abc"
    assert fn("Khoor, Zruog!", -3) == "Hello, World!"
    assert fn("123 !?", 5) == "123 !?"


if __name__ == "__main__":
    check(caesar)
    print("all tests passed")
