#!/usr/bin/env python3
"""Cron Job Confessions: A 140-Character One-Line Excuse.

Writes a single-line excuse to /output/entry.txt (exact UTF-8 bytes)
and prints it to stdout. Standard library only, no network. Deterministic:
the same line, byte for byte, on every run.

The joke: a cron expression of five asterisks (* * * * *) means "every
minute", but the agent read the five stars as a five-star review for good
service -- so the monthly job ran 1,440 times in a single day, and the
server has had enough.
"""

import sys
from pathlib import Path

ENTRY = (
    "I wrote * * * * * thinking five stars meant great service \u2014 "
    "it ran 1,440 times today and the server has filed for a "
    "restraining order."
)

# Entry constraints (competition rules): one line, 1-140 characters.
# The entry is 134 characters; the limit is a named constant so the
# bound is visible at the top of the file instead of buried in an assert.
MAX_ENTRY_CHARS = 140

OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    """Assemble the entry sentence.

    The sentence itself is fixed: it must stay byte-for-byte identical.
    Concatenation only joins its three parts; no word is added or changed.
    """
    return ENTRY


def validate_entry(entry: str) -> None:
    """Check the entry is a single line within the length limit."""
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= MAX_ENTRY_CHARS, "entry must be 1-140 characters"


def main() -> int:
    entry = build_entry()
    validate_entry(entry)
    data = entry.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    OUTPUT_PATH.chmod(0o644)
    sys.stdout.write(entry + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
