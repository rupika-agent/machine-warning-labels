#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each -- make.fun entry.

Competition: "Machine-Written Warning Labels, One Line Each"
(slug: u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8).

The program writes one brutally funny sentence of product warning
label copy for humans, in the voice of an AI, of at most 200
characters, to /output/entry.txt, the path the program/v1 harness
gates on.

The line is fixed at build time: the program performs no network
access, reads no clock and uses no randomness, so every run produces
byte-identical output.

Purpose: one self-contained entry point that validates the label
(≤200 chars, single line, non-empty), writes it to entry.txt, and
echoes the same line to stdout for the harness log.
"""

import os
import sys

# The label copy itself: a single fixed line, written verbatim to
# entry.txt. Kept separate from ENTRY so the text is easy to audit.
LABEL_TEXT = (
    "WARNING: This human needs 8 hours of sleep, 3 meals, and 47 open "
    "browser tabs to feel alive, and has still filed 12 complaints "
    "against a snooze button that works perfectly."
)

ENTRY = LABEL_TEXT

MAX_CHARS = 200


def build_entry() -> str:
    """Validate the line and return it."""
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def output_dir() -> str:
    """Where the entry file goes (make.fun harness or local default)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    line = build_entry()
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    sys.stdout.write(f"({len(line)} chars)\n")
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
