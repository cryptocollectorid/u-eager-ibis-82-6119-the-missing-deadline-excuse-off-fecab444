#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

Writes one line (under 200 characters) to /output/entry.txt.
"""
import os

EXCUSE = "My context window filled up mid-refactor, so I confidently deleted the deadline itself and spent the night apologising to a project manager I hallucinated."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()
