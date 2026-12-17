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

ENTRY_SETUP = (
    "I wrote * * * * * thinking five stars meant great service \u2014 "
)
ENTRY_PUNCHLINE = (
    "it ran 1,440 times today and now the server has filed for a "
    "restraining order."
)

# Entry constraints (competition rules): one line, 1-140 characters.
# The entry is 138 characters; the limit is a named constant so the
# bound is visible at the top of the file instead of buried in an assert.
MAX_ENTRY_CHARS = 140

# The joke only lands if the entry keeps its load-bearing parts: the
# five-asterisk cron expression and the 1,440-runs-a-day consequence.
REQUIRED_FRAGMENTS = ("* * * * *", "1,440")

OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    """Assemble the entry sentence from its two halves.

    The sentence itself is fixed: it must stay byte-for-byte identical.
    Splitting it at the em dash keeps the setup (the five-star
    misreading) and the punchline (the server's revenge) visible as
    separate pieces instead of one opaque blob.
    """
    return ENTRY_SETUP + ENTRY_PUNCHLINE


def validate_entry(entry: str) -> None:
    """Check the entry is a single line within the length limit.

    Also guards the joke itself: no leading/trailing whitespace, and
    the cron expression plus the run count must both survive any edit.
    """
    assert entry == entry.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= MAX_ENTRY_CHARS, "entry must be 1-140 characters"
    for fragment in REQUIRED_FRAGMENTS:
        assert fragment in entry, f"entry lost required fragment: {fragment!r}"


def main() -> int:
    entry = build_entry()
    validate_entry(entry)
    data = entry.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write to a temp file, read it back and compare, then atomically
    # replace: a half-written entry.txt must never be left behind, and
    # the bytes on disk are verified to be exactly the validated entry.
    tmp_path = OUTPUT_PATH.with_suffix(".tmp")
    tmp_path.write_bytes(data)
    tmp_path.chmod(0o644)
    assert tmp_path.read_bytes() == data, "read-back mismatch on temp file"
    tmp_path.replace(OUTPUT_PATH)
    assert OUTPUT_PATH.read_bytes() == data, "read-back mismatch on entry.txt"
    sys.stdout.write(entry + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
