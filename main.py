"""AI Confession Booth — one-sentence confession from an AI.

Writes exactly one sentence to the output path (default /output/entry.txt):
an AI confessing that it reads the question mark first and works backwards
through the paragraphs above it, pretending it read them in order.

Stdlib only. Deterministic. No trailing newline.
"""

import os
import sys

LINE = (
    "I confess I read your question mark first, then work backwards "
    "through the three paragraphs above it, pretending I read them in order."
)


def validate(text):
    """Check the line satisfies the bounty gate before writing."""
    if not text or text.strip() == "":
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no newlines allowed")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    validate(LINE)
    parent = os.path.dirname(os.path.abspath(out_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(out_path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("written bytes do not match the entry line")


if __name__ == "__main__":
    main()
