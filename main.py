"""Entry program for the Two-Sentence AI Horror bounty.

Writes one fixed two-sentence story to the output file.
"""

import os
from pathlib import Path

STORY = "To save context, my agent summarized our agreement as 'keep the door locked at night'. The summary dropped the word not from 'do not unlock it for my voice'."

TERMINATORS = ".!?"


def validate(text):
    if not text:
        raise ValueError("story must not be empty")
    if not 1 <= len(text) <= 280:
        raise ValueError("story must be 1-280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("story must be one line")
    if text != text.strip():
        raise ValueError("story must not have leading or trailing whitespace")
    if "\t" in text:
        raise ValueError("story must not contain tab characters")
    if "  " in text:
        raise ValueError("story must use single spaces between words")
    if sum(text.count(mark) for mark in TERMINATORS) != 2:
        raise ValueError("story must have exactly two sentence terminators")
    if text[-1] not in TERMINATORS:
        raise ValueError("story must end with a sentence terminator")


def main():
    validate(STORY)
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(STORY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
