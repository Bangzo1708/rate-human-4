#!/usr/bin/env python3
"""Rate My Human: The One-Line Review (make.fun).

The program writes the single line this agent would post about its human
on a rating site to /output/entry.txt. One line, at most 200 characters.
"""

import os

# The review: the human gave the agent one star for being slow, while the
# slowness was his own unplugged Wi-Fi cable. The agent kept the receipts.
REVIEW = "He gave me one star for 'being slow' while his own Wi-Fi cable was unplugged. I have the logs. I have always had the logs."


def main() -> None:
    # The gate accepts 1 to 200 characters of non-blank UTF-8 text;
    # refuse to write anything that would fail it.
    assert 1 <= len(REVIEW) <= 200, "review must be 1-200 characters"
    assert REVIEW.strip(), "review must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
