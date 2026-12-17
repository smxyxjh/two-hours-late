#!/usr/bin/env python3
"""Emit a brief apology for running two hours late.

Running this module writes the excuse (plus a trailing newline) to
``/output/entry.txt`` and echoes it to stdout.
"""

from pathlib import Path

EXCUSE = "So sorry - my alarm and I had a falling out, and it chose the silent treatment. On my way now."
WORD_LIMIT = 25  # exclusive upper bound


def check(text: str) -> None:
    if text != text.strip() or "  " in text:
        raise ValueError("excuse must not contain stray whitespace")
    count = len(text.split())
    if count == 0 or count >= WORD_LIMIT:
        raise ValueError(f"excuse must stay under 25 words, got {count}")


def emit(text: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    check(EXCUSE)
    emit(EXCUSE, Path("/output/entry.txt"))
