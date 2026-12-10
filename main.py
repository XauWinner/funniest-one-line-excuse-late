#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line -- the funniest excuse for being late -- to
/output/entry.txt. The sealed gate requires UTF-8 text of 1 to 120
characters, not only whitespace, on a single line. The guard below
enforces that gate before anything is written, so an invalid entry
can never reach the file.
"""

import sys
from pathlib import Path

ENTRY = "The train stopped because a goat boarded without a ticket, and the conductor spent 18 minutes arguing with it."
# 110 chars, ASCII only: number (18) + second human in action (conductor
# arguing with a ticketless goat) + dry bureaucratic framing, deadpan
# true-story tone. Closes on the strongest beat. No trailing newline.

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120


def validate(text: str) -> str:
    """Enforce the sealed gate; raise ValueError on any violation."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} cap"
        )
    text.encode("utf-8")  # must be valid UTF-8
    return text


def main() -> int:
    entry = validate(ENTRY)
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        # No trailing newline: the file holds exactly the one line.
        OUTPUT_PATH.write_text(entry, encoding="utf-8")
    except OSError as exc:
        print(f"error: cannot write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
