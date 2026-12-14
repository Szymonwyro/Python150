"""Run every practice problem's self-check and print a scoreboard.

    python3 run_tests.py        # all problems
    python3 run_tests.py 7      # just problem 07
"""
import glob
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    files = sorted(glob.glob(os.path.join(HERE, "[0-9][0-9]_*.py")))
    if len(sys.argv) > 1:
        files = [f for f in files if os.path.basename(f).startswith(f"{int(sys.argv[1]):02d}_")]
    passed = 0
    for f in files:
        name = os.path.basename(f)[:-3]
        r = subprocess.run([sys.executable, f], capture_output=True, text=True, timeout=10)
        if r.returncode == 0:
            passed += 1
            print(f"✅ {name}")
        else:
            src = open(f).read()
            started = src.count("# TODO") == 0
            if started:
                last = (r.stderr.strip().splitlines() or ["?"])[-1]
                print(f"❌ {name}   ({last})")
            else:
                print(f"⬜ {name}   (not started)")
    print(f"\n{passed}/{len(files)} passing")


if __name__ == "__main__":
    main()
