#!/usr/bin/env python3
"""The funniest AI agent joke, as one line of text.

The joke lives as a list of words joined by single spaces, so the
word order is the whole program. The program measures the joined
line against the gate (a single line, 1 to 280 characters, more
than blank) and writes it to entry.txt in the harness directory,
or /output when none is named. Standard library only; the same
bytes come out on every run.
"""

import os

WORDS = [
    "I", "spawned", "six", "subagents", "to", "fix", "one", "bug,",
    "but", "their", "status", "reports", "evicted", "the", "error",
    "from", "my", "context", "window.",
]

SMALLEST = 1
LARGEST = 280
OUTFILE = "entry.txt"


def join_words(words):
    """Join the words with single spaces into the joke."""
    if any(not word for word in words):
        raise SystemExit("blank word in the joke")
    return " ".join(words)


def passes(line):
    """True when the line fits the sealed gate: one line, inside the
    character band, and carrying more than whitespace."""
    if not SMALLEST <= len(line) <= LARGEST:
        return False
    if len(line.splitlines()) != 1:
        return False
    if "  " in line:
        return False
    return bool(line.strip())


def place():
    """The entry.txt path: the harness directory, else /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, OUTFILE)


def store(target, line):
    """Write the line, then read it back as bytes and refuse a mismatch."""
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(target, "rb") as handle:
        if handle.read() != line.encode("utf-8"):
            raise SystemExit("entry.txt does not hold the joke")


def main():
    line = join_words(WORDS)
    if not passes(line):
        raise SystemExit("joke fails the gate")
    store(place(), line)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
