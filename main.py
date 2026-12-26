#!/usr/bin/env python3
"""Entry for the make.fun bounty: What an Empty Coffee Cup
Would Text You at 3 PM.

Writes the empty mug's text message to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""

import os

# The mug's 3 PM text, 65 characters (gate: 1-160): it has
# been sitting empty for hours and has stopped being polite
# about the missing refill.
LINE = "I have been empty since 11. This is not a phase, this is neglect."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
