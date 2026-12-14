"""
14 - Build a MinStack Class                   Medium | classes / dunder methods
-------------------------------------------------------------------------------
Implement a `MinStack` class:

    push(x)     add x to the top
    pop()       remove and return the top (raise IndexError if empty)
    peek()      return the top without removing it (IndexError if empty)
    get_min()   return the smallest element, in O(1) time
    len(stack)  number of elements  (implement __len__)
    bool(stack) False when empty     (free once __len__ exists)

Example:
    s = MinStack(); s.push(3); s.push(1); s.push(2)
    s.get_min() -> 1;  s.pop() -> 2;  s.pop() -> 1;  s.get_min() -> 3
"""
from __future__ import annotations


class MinStack:
    def __init__(self):
        # TODO
        pass

    def push(self, x: int) -> None:
        # TODO
        pass

    def pop(self) -> int:
        # TODO
        pass

    def peek(self) -> int:
        # TODO
        pass

    def get_min(self) -> int:
        # TODO
        pass

    def __len__(self) -> int:
        # TODO
        pass


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    s = fn()
    assert len(s) == 0 and not s
    s.push(3); s.push(1); s.push(2)
    assert len(s) == 3 and s
    assert s.peek() == 2
    assert s.get_min() == 1
    assert s.pop() == 2
    assert s.pop() == 1
    assert s.get_min() == 3
    s.push(3)
    assert s.get_min() == 3
    s.pop(); s.pop()
    try:
        s.pop()
        assert False, "pop on empty should raise IndexError"
    except IndexError:
        pass


if __name__ == "__main__":
    check(MinStack)
    print("all tests passed")
