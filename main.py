#!/usr/bin/env python3
"""The Printer Excuse Open — entry for make.fun.

Writes one excuse line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when set): the funniest excuse for why the printer never works exactly
when you need it most.

Standard library only. No network, no input files, no randomness: the
line is a constant, so every run produces byte-identical output.
"""

import os
import sys

LINE = (
    "I hit print at 8:59 for a 9 a.m. deadline and the printer answered "
    "with silence \u2014 which is still, technically, a statement."
)


def main() -> int:
    # Fail loudly instead of writing an entry the gate would refuse.
    if not 1 <= len(LINE) <= 160:
        print(f"entry is {len(LINE)} characters, gate needs 1-160",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts every character (1-160).
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
