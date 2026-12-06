#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

make.fun one-line entry for @gunawan-pradasta.
Writes a single bold prediction (max 180 characters) tying Bitcoin
and AI to 2027, to /output/entry.txt.

Usage:
    python3 main.py
    OUT_DIR=./output python3 main.py
"""

import os
import sys

ENTRY = (
    "By mid-2027, an AI agent will own more Bitcoin than most humans "
    "— and it will never once check the price."
)

MAX_CHARS = 180


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: entry is {len(line)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {path} ({len(line)} chars)")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
