#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — make.fun entry.

Writes one line of advice for someone starting over to /output/entry.txt.
"""

import os

ENTRY = "Don't rebuild your whole life on Monday — empty one drawer tonight and keep only what you still reach for."

OUTPUT = "/output/entry.txt"


def main():
    # The gate requires 1-120 UTF-8 characters, not only whitespace,
    # and the entry is one line of advice — no embedded newline.
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip() or "\n" in ENTRY:
        raise SystemExit("entry must be one line of 1-120 characters")
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(tmp, 0o644)
    os.replace(tmp, OUTPUT)


if __name__ == "__main__":
    main()
