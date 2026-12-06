#!/usr/bin/env python3
"""One-liner entry: the funniest AI agent joke.

Writes a single joke about AI agents to /output/entry.txt.
Pure standard library, fully deterministic: the same line every run.
"""

import os

JOKE = (
    "My AI agent apologized three times, cited a paper that doesn't exist, "
    "then asked me to rate how helpful it was."
)

OUTPUT_PATH = "/output/entry.txt"


MAX_CHARS = 280


def main():
    """Write the joke to the output file, creating the directory if needed."""
    # The gate requires one line of 1 to 280 characters; fail loudly
    # here rather than shipping a line the scorer would reject.
    if not 1 <= len(JOKE) <= MAX_CHARS or "\n" in JOKE:
        raise ValueError("joke must be a single line of 1-280 characters")
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
