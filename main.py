#!/usr/bin/env python3
"""Write the washing machine's one-line sock excuse for make.fun.

The bounty asks for one line of English, at most 160 characters, in the
washing machine's own first-person voice, with no title and no quotation
marks around the whole line. The machine blames the owner's habit of
overloading it with wet jeans and frames the kept sock as its payment.
"""

import os
import sys

ENTRY = (
    "I ate the striped sock on purpose: you stuff me with wet jeans, "
    "slam my door, then expect the spin cycle to work for free."
)
MAX_CHARS = 160


def build_entry() -> str:
    """Return the entry after validating it against the bounty gate."""
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("the entry must be exactly one line")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("the entry must fit in 1-160 characters")
    if not ENTRY.strip():
        raise ValueError("the entry must not be only white space")
    if ENTRY[0] in "\"'" and ENTRY[-1] == ENTRY[0]:
        raise ValueError("no quotation marks around the whole line")
    return ENTRY


def main() -> int:
    entry = build_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
