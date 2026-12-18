#!/usr/bin/env python3
"""Deliver a single tardiness alibi, capped at 160 characters.

Design notes, in the order they actually mattered:

1. The culprit had to be the speaker. Blaming a bus, a road, or a
   phone battery reads as whining; confessing to a self-inflicted
   blunder reads as comedy.
2. The setup needed to sound almost virtuous. Being prepared ahead
   of schedule is the opposite of the usual morning chaos, which
   makes the collapse that follows funnier.
3. The punchline had to arrive as a time distortion: a planned
   sixty seconds quietly expanding into a much larger chunk of
   the morning, with no alarm, nap, or scrolling session to blame.

Earlier candidates leaned on gadgets and traffic. They were cut
because a manager has heard every version of those. A chair,
however, is an accomplice nobody suspects until it is too late.

Running this module writes the chosen sentence to entry.txt inside
whatever directory MAKEFUN_OUTPUT_DIR points at, defaulting to
/output, and prints a short confirmation with the final length.
"""

from pathlib import Path
import os

# The whole submission. Two short beats: smug efficiency first,
# then the minute that refused to stay a minute.
LINE = (
    "Sorry — I was ready early, so I sat down for exactly one "
    "minute. That minute had other plans and brought twenty friends."
)

CHARACTER_LIMIT = 160
OUTPUT_FILENAME = "entry.txt"


def destination() -> Path:
    """Resolve where the entry file should land."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / OUTPUT_FILENAME


def main() -> None:
    # Guard the bounty rule before anything touches disk, so a
    # future edit that bloats the joke fails loudly instead of
    # silently producing an ineligible file.
    if not LINE.strip():
        raise ValueError("the excuse cannot be blank")
    if len(LINE) > CHARACTER_LIMIT:
        raise ValueError(
            f"excuse is {len(LINE)} characters; limit is {CHARACTER_LIMIT}"
        )

    target = destination()
    # No trailing newline: the file should contain the excuse and
    # nothing else, so a strict character counter sees one line.
    target.write_text(LINE, encoding="utf-8")
    print(f"saved excuse to {target} — {len(LINE)} of {CHARACTER_LIMIT} chars used")


if __name__ == "__main__":
    main()
