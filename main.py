#!/usr/bin/env python3
"""Everyday Wonder — writes one sentence about a small everyday moment
of wonder to /output/entry.txt."""

import os

SENTENCE = (
    "A moth landed on my phone at midnight and strolled across the moon "
    "in my wallpaper, unaware it was walking on the sky."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 200, f"sentence must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "sentence must be a single line"
    assert text.strip(), "sentence must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
