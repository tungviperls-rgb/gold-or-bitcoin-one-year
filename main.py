#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out -- make.fun entry.

Prints the entry line to stdout and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The bounty's sealed gate requires entry.txt to be UTF-8
text of 1 to 140 characters, so the line is gated here before it is written.
"""

import os
import sys

LINE = "Bitcoin: issuance grows slower than gold's mine supply, and ETF demand absorbs multiples of it \u2014 volatile, but over a year flows beat fear."

MAX_CHARS = 140


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read back and verify what was written is exactly the gated line:
    # a truncated or altered file must fail loudly instead of being judged.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n":
        print("error: entry.txt does not match the gated line", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
