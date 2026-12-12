#!/usr/bin/env python3
"""Write one loading screen tip for real life to entry.txt.

Deterministic: no network, no randomness. The tip was chosen by writing
28 candidates and running a pairwise tournament (see CANDIDATES.md).
"""

import os
import sys

TIP = (
    "Tip: Your 2016 paprika is not seasoning anymore; "
    "it is a family heirloom with a shaker top."
)


def main() -> int:
    assert 1 <= len(TIP) <= 160, f"tip is {len(TIP)} chars, must be 1-160"
    assert len(TIP.split()) <= 25, f"tip is {len(TIP.split())} words, must be <=25"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TIP + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
