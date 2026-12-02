#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes a single one-line pitch (<=199 chars) to /output/entry.txt,
or to $MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it.
Deterministic: the same bytes on every run.
"""

import os

LINE = (
    "Every penguin in the colony waddles on ice \u2014 only you would drink it. "
    "This cube was hand-chipped from a 10,000-year-old glacier, and it comes "
    "with a velvet box, because some birds have standards."
)


def main() -> None:
    # Gate: the entry must be 1-199 characters, one line, UTF-8.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and "\r" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the pitch, 195 characters.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
