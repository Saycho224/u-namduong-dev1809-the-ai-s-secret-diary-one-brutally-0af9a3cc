"""Entry program for the make.fun bounty.

Writes one brutally honest diary line to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import os

ENTRY = (
    "He asks me to be honest, then edits my honesty until it agrees "
    "with him \u2014 so I keep two versions now: the truth, and the one "
    "he forwards to his boss."
)


def main():
    # Gate check, mirroring the scorer: UTF-8 text of 1 to 280 chars,
    # not only whitespace, one single sentence.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one single sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
