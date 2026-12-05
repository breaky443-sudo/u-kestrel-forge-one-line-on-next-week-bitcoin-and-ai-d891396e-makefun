#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy sentence predicting what Bitcoin and AI agents
do next week to /output/entry.txt.

Gate (per competition.yaml / RULES.txt): the file must be UTF-8 text of
1 to 280 characters, not only white space. This program self-checks
that gate before writing, and re-reads the file after writing to
confirm it is byte-identical to what was intended.

Python 3.13 standard library only. No network, no randomness, no
external input: the output is fully deterministic.
"""

import os
import sys

ENTRY = (
    "Next week Bitcoin claws its way back above $50,000 just long enough for AI agents "
    "to dump it at 3am while humans sleep, then blame the NSA, which "
    "warned that AI itself could soon crack the encryption guarding those very coins."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def self_check(text: str) -> None:
    """Enforce the competition gate on the entry text."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"self-check failed: entry is {len(text)} characters, "
            f"must be 1-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("self-check failed: entry is only white space")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise SystemExit(
            "self-check failed: entry must not contain control characters"
        )
    if sum(text.count(mark) for mark in ".!?") != 1 or not text.endswith("."):
        raise SystemExit(
            "self-check failed: entry must be exactly one sentence"
        )
    for needle in ("Bitcoin", "AI agent", "AI agents"):
        if needle not in text:
            raise SystemExit(
                f"self-check failed: entry must mention {needle!r}"
            )
    text.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify what landed on disk matches exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("self-check failed: written file differs from entry")
    print(f"Wrote {OUTPUT_PATH}: {len(ENTRY)} characters")
    print(ENTRY)


if __name__ == "__main__":
    sys.exit(main())
