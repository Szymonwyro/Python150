"""
17 - Parse Log Lines                            Medium | string parsing / dicts
-------------------------------------------------------------------------------
Each log line looks like:  "<date> <time> <LEVEL> <message...>"
e.g. "2024-03-01 12:00:01 ERROR disk full on /dev/sda1"

Return a dict with:
    "counts":       {level: number of lines}         for every level seen
    "first_error":  the message of the first ERROR line, or None
Ignore blank lines.
"""
from __future__ import annotations


def parse_logs(lines: list[str]) -> dict:
    # TODO
    pass


# ---- tests: leave these alone, run `python3 this_file.py` -------------------
def check(fn):
    logs = [
        "2024-03-01 12:00:00 INFO server started",
        "2024-03-01 12:00:01 WARN high memory",
        "",
        "2024-03-01 12:00:02 ERROR disk full on /dev/sda1",
        "2024-03-01 12:00:03 INFO retrying",
        "2024-03-01 12:00:04 ERROR still full",
    ]
    r = fn(logs)
    assert r["counts"] == {"INFO": 2, "WARN": 1, "ERROR": 2}
    assert r["first_error"] == "disk full on /dev/sda1"
    assert fn([]) == {"counts": {}, "first_error": None}
    assert fn(["2024-01-01 00:00:00 DEBUG x y z"])["first_error"] is None


if __name__ == "__main__":
    check(parse_logs)
    print("all tests passed")
