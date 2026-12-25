#!/usr/bin/env python3
"""Write one punchy one-line excuse for being late to work.

The excuse pairs a believable workplace snag (a badge that will not scan)
with an explicit demand to prove employment, then pays that setup off
with the most useless insider knowledge imaginable, saved for the end:
only a real employee knows which meeting room smells like burnt popcorn.
The colon before the proof is the comic beat -- formal expectation on
one side, absurdly specific office trivia on the other.
"""

from pathlib import Path

LINE = (
    "Sorry I'm late — my badge wouldn't scan, so security made me prove "
    "I work here: I named the meeting room that smells like burnt popcorn."
)


def output_path() -> Path:
    """Prefer the harness output directory; fall back to a local one."""
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir / "entry.txt"
    local_dir = Path(__file__).resolve().parent / "output"
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    # Gate checks, mirroring the sealed scorer: UTF-8 text, 1-140
    # characters (the shipped line is 136), not only whitespace,
    # exactly one line. Nothing may trail after the punchline, so the
    # burnt-popcorn room stays the last thing the reader hits.
    assert 1 <= len(LINE) <= 140, f"excuse must be 1-140 chars, got {len(LINE)}"
    assert LINE.strip(), "excuse must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "excuse must be one line"
    LINE.encode("utf-8")  # raises if the line is not encodable as UTF-8
    path = output_path()
    path.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
