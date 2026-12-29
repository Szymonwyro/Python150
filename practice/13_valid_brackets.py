"""
13 - Valid Brackets                                      Easy | lists as stacks
-------------------------------------------------------------------------------
Given a string containing only ()[]{}, return True if every bracket is
closed by the same type, in the correct order.

Example:
    Input:  "([]{})"
    Output: True
    Input:  "([)]"
    Output: False
"""
from __future__ import annotations


def is_valid(s: str) -> bool:
    bracket_map = {")": "(", "]" : "[", "}": "{"}
    stack = []

    for char in s:

        if char in bracket_map: # checks closing brackets
            top = stack.pop() if stack else '#'

            if bracket_map[char] != top:
                return False
            
        else:
            stack.append(char)

    return not stack


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    assert fn("()") is True
    assert fn("()[]{}") is True
    assert fn("([]{})") is True
    assert fn("(]") is False
    assert fn("([)]") is False
    assert fn("((") is False
    assert fn("") is True
    assert fn("]") is False


if __name__ == "__main__":
    check(is_valid)
    print("all tests passed")
