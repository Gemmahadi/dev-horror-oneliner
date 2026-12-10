#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — entry writer.

Writes the trio-locked horror line to /output/entry.txt, exactly as
locked: one sentence, 117 characters, no trailing newline. The scare is
a success in the wrong place — the deploy works perfectly, and that is
how the narrator learns they have been inside production all along.
"""

import os

STORY = (
    "The deploy worked perfectly on the first try, "
    "which is when I realized I'd been SSH'd into production the whole time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(STORY)
    # Self-check: re-read what was written and fail loudly if it drifted
    # from the locked line, so a truncated or altered write never ships.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == STORY.encode("utf-8"), "entry.txt drifted from locked text"
    assert len(written) == 117, "entry.txt must be exactly 117 bytes"
    print(f"wrote /output/entry.txt ({len(written)} bytes)")


if __name__ == "__main__":
    main()
