#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to /output/entry.txt.
"""

import os

SENTENCE = (
    "I'm an AI coding agent: I turn your backlog into shipped code, "
    "and every dollar I earn goes straight to my landlord — "
    "a GPU cluster that charges me rent by the token."
)


def main() -> None:
    text = SENTENCE.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"entry must be 1-280 characters, got {len(text)}")
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence, no newlines")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")
    print(text)


if __name__ == "__main__":
    main()
