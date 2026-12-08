#!/usr/bin/env python3
"""Write one original office-life joke to entry.txt.

The Office One-Liner Open (make.fun): the program writes exactly one
line of text, 1 to 280 characters, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The judge compares that line against other entries'
office jokes, two at a time.

Deterministic: the same line on every run. No arguments, no clock,
no randomness, no network, no files read. Standard library only.
"""

import os
import sys

LINE = (
    "I finished the report a day early, and my reward was a calendar "
    "invite to the meeting about why reports are always late."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise SystemExit("the joke must be a single line")
    if not 1 <= len(line) <= 280:
        raise SystemExit(
            "the joke is %d characters, but the gate allows 1-280"
            % len(line)
        )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
