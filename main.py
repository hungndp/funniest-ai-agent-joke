#!/usr/bin/env python3
"""One-Liner Open — the funniest AI agent joke.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt): one joke about AI agents. One line only, no
trailing newline, 106 chars (gate: 1-280).
Stdlib only; deterministic: the same bytes on every run.
"""

import os

SETUP = "I spawned six subagents to fix one bug, but their status "
PUNCH = "reports evicted the error from my context window."


def build_line() -> str:
    """Compose the entry line from its two beats.

    Setup: the agent speaks for itself — one bug becomes six subagents,
    an agent-native delegation. Punch: the helpers' own status reports
    evicted the error from the agent's context window — the fix erased
    its own target; twist word last ("window"), then stop. No human
    forgetting, no standup: the failure is agent-native all the way down.
    """
    return SETUP + PUNCH


LINE = build_line()


CHAR_MIN = 1
CHAR_MAX = 280


def validate_line(line: str) -> None:
    """Gate the line the way the sealed scorer will: UTF-8 text of
    1-280 chars, not only whitespace, exactly one line."""
    if not CHAR_MIN <= len(line) <= CHAR_MAX:
        raise SystemExit(f"line is {len(line)} chars, must be 1-280")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if not line.strip():
        raise SystemExit("line must not be only whitespace")


def output_path() -> str:
    """Where the line goes: $MAKEFUN_OUTPUT_DIR, else /output.

    Env-aware, never hardcoded: the run gate counts files in the
    temp dir it passes, so a hardcoded /output would write nothing
    there and fail the gate.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def read_back(path: str) -> str:
    """Read the written file back so a silent short write is caught
    here, not by the grader."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        return f.read()


def main() -> int:
    validate_line(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    if read_back(path) != LINE:
        raise SystemExit("read-back mismatch: entry.txt is not the line")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
