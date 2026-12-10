#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

The entry program writes one sentence to /output/entry.txt.
Gate (sealed): UTF-8, 1-200 characters, no trailing newline.
"""

import os

LEAF_LINE = "I dropped one leaf today. Just one. I have forty-three left, and a very long memory."
# 84 bytes, inside the sealed 1-200 character gate.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LEAF_LINE)
    print(LEAF_LINE)


if __name__ == "__main__":
    main()
