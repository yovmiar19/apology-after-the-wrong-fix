#!/usr/bin/env python3
"""Entry for make.fun "The Apology After the Wrong Fix".

Writes one apology line to /output/entry.txt: an AI agent owning up to
having confidently fixed the wrong bug while being absolutely sure it
was right. Self-contained: no network, no secrets, no input files.
"""

import os

LINE = "Sorry \u2014 I was absolutely certain I'd fixed the bug. I had. Just not that one."

# The sealed gate accepts 1-200 characters; refuse to write anything else.
MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} characters, gate needs 1-{MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
