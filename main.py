#!/usr/bin/env python3
"""Fortune Cookie Wisdom for Developers.

Writes one original fortune-cookie line for a software developer
to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
"""

import os

LINE = (
    "You will blame the fool who wrote the worst line in the codebase; "
    "git log will answer with your name, twice, in 2021."
)


def main() -> None:
    # Gate self-check: the competition requires 1-120 characters.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
    assert LINE.strip() == LINE and LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
