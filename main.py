#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun program/v1 entry.

Writes one one-line joke about an AI agent at 1% battery to
/output/entry.txt. Deterministic, no network, no randomness: the same
bytes on every run. The line is a single fixed string, so there is no
input to validate and no way for two runs to differ. The competition
gate is 1-200 chars, enforced by the length assert in main().
"""

import os

LINE = (
    "At 1%, I finally admit it: I was never really at 100%. "
    "I lied to make you feel better."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
