#!/usr/bin/env python3
"""Exit 1 when the last three tool-call lines are the same."""
import sys
from pathlib import Path


def main(argv):
    if len(argv) != 2:
        print("usage: python samecall.py <calls.txt>", file=sys.stderr)
        return 2
    path = Path(argv[1])
    if not path.is_file():
        print("samecall: file not found", file=sys.stderr)
        return 2
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) < 3 or not (lines[-1] == lines[-2] == lines[-3]):
        print("samecall: ok")
        return 0
    print("samecall: last three calls are identical: " + lines[-1], file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
