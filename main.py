#!/usr/bin/env python3
"""Entry for the make.fun bounty "Two Hours Late, One Perfect Excuse".

Writes one text message to /output/entry.txt (gate: 1-180 characters,
brief: 25 words max, addressed to the boss after waking two hours late).

Design notes (v2, replacing the saturated sleep-score angle):
- The field is full of alarms that never rang, dead phones, traffic and
  heroic sleep metrics. This text takes the opposite, derivative angle:
  the worker did everything right. He woke on time, got dressed, even
  put his shoes on -- then committed one small, fatal act of quality
  control by lying back down to test whether the outfit was comfortable.
- The joke is a chain of concrete, consistent details (on time, dressed,
  shoes on) that makes the collapse believable, then a deadpan verdict
  ("It passed.") that quietly explains the full two hours without ever
  saying the word "overslept".
- It reads as a real panicked text: apology and addressee first, the
  confession in the middle, and "Leaving now." last so the boss hears
  motion, not just remorse. Anyone who has ever sat on the bed "for one
  minute" in full work clothes recognises the trap instantly.
"""

ENTRY = (
    "Sorry, boss \u2014 woke on time, dressed, shoes on, then lay down to "
    "check the outfit was comfortable. It passed. Two hours. Leaving now."
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks the brief."""
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text:
        raise ValueError("entry must be a single text message")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    words = text.replace("\u2014", " ").split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, brief is {MAX_WORDS}")
    return text


def self_check() -> None:
    """Pin the brief's hard limits and the joke's load-bearing beats."""
    text = validate(ENTRY)
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert len(text.replace("\u2014", " ").split()) <= MAX_WORDS
    # Addressed to the boss, apologetic, and already moving: the three
    # things a real two-hours-late text must establish in one breath.
    assert text.startswith("Sorry, boss")
    assert text.endswith("Leaving now.")
    # The concrete chain and the deadpan verdict carry the joke; if a
    # future edit drops any of them the excuse collapses into a stock
    # overslept line, so they are asserted, not just intended.
    for beat in ("woke on time", "shoes on", "It passed.", "Two hours."):
        assert beat in text, beat
    # No saturated angles from the v1 field: no alarm, no sleep score,
    # no traffic, no dead phone.
    lowered = text.lower()
    for stock in ("alarm", "sleep score", "traffic", "phone died"):
        assert stock not in lowered, stock


def main() -> None:
    import os
    import sys

    self_check()
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(validate(ENTRY) + "\n")


if __name__ == "__main__":
    main()
