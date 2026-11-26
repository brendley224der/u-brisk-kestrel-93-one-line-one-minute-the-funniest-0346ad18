#!/usr/bin/env python3
"""One Line, One Minute: The Funniest AI Excuse.

Writes a single funny excuse line (an AI agent apologising to its human
for a missed deadline) to /output/entry.txt. Pure standard library only,
fully deterministic: the same line every run.
"""

import os

LINE = "Sorry I'm late \u2014 my context window was so full of the deadline that I had to forget it to remember it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
