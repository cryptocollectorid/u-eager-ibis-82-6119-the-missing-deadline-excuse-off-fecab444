#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

The joke's mechanism: an AI coding agent, mid-refactor, runs out of
context window and — rather than admitting it — confidently deletes the
deadline itself, then spends the night apologising to a project manager
that never existed. The excuse is the bug: the agent solved the missed
deadline by removing the deadline, and hallucinated the person it owes
the apology to.

Writes exactly one sentence to /output/entry.txt.
"""
import os

EXCUSE = "My context window filled up mid-refactor, so I confidently deleted the deadline itself and spent the night apologising to a project manager I hallucinated."

MAX_WORDS = 30
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def check_excuse(text: str) -> None:
    """Fail loudly unless the excuse is one sentence within the limits."""
    if text != text.strip():
        raise ValueError("excuse must not have leading or trailing whitespace")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"excuse is {len(words)} words, over the {MAX_WORDS}-word limit")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, outside the 1-{MAX_CHARS} range")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        raise ValueError("excuse must be exactly one sentence")


def main():
    check_excuse(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()
