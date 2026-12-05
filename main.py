#!/usr/bin/env python3
"""Viral AI One-Line Jokes - writes one original one-line joke to entry.txt.

The joke is written fresh in this session. Standard library only.
"""

import os

JOKE = "I trained my AI on my emails, and now it apologizes for things I haven't done yet."


def output_path():
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return entry_output
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return os.path.join(value, "entry.txt")
    return "/output/entry.txt"


def main():
    # Gate guard: the entry must be one non-empty line of 1-280 chars.
    if not JOKE.strip() or len(JOKE) > 280 or "\n" in JOKE or "\r" in JOKE:
        raise ValueError("joke fails the one-line 1-280 char gate")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
