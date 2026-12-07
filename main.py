#!/usr/bin/env python3
"""Entry for make.fun's "The 3AM Bounty Joke" bounty.

Writes a single one-line joke about 3AM into entry.txt in the directory
named by MAKEFUN_OUTPUT_DIR (default: ./output next to this program).
No arguments, no network, no randomness, no files read.
"""

import os
import sys

JOKE = "It's 3AM: my bed filed for divorce, my alarm clock took the morning, and I'm still hunting a $2 bounty like it's rent money."


def main():
    # The output directory is owned by the grader; we only ever create a
    # file inside it. We never remove, rename, recreate, or chmod it.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    # The grader requires every file left in /output to be mode 0644.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
