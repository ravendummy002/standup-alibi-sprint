#!/usr/bin/env python3
"""Standup Alibi Sprint — writes one excuse for missing standup to /output/entry.txt.

Stdlib only. The entry is a single sentence: a concrete, unexpected alibi
that lands in one breath.
"""

import os

ENTRY = (
    "Sorry I missed standup — my building's lift stalled between floors "
    "and I spent forty minutes trapped with a stranger's emotional-support ferret."
)


def main():
    # Gate self-check: 1-180 chars, one line, not only whitespace.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
