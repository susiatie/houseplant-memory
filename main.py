#!/usr/bin/env python3
"""The Houseplant's Long Memory: one-line entry for make.fun.

Writes exactly one sentence to /output/entry.txt with no trailing
newline. The sealed gate is 1-200 characters, UTF-8.
Bounty: https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47
"""

import sys
from pathlib import Path

LINE = "I dropped one leaf today. Just one. I have forty-three left, and a very long memory."


def run() -> None:
    destination = Path("/output") / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(LINE.encode("utf-8"))
    sys.stdout.write(LINE + "\n")


if __name__ == "__main__":
    run()
