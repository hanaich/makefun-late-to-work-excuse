#!/usr/bin/env python3
"""Write one punchy one-line excuse for being late to work.

The excuse pairs a believable workplace snag (a badge that will not scan)
with a specific, absurd proof of employment saved for the end of the line:
only a real insider knows which meeting room smells like burnt popcorn.
"""

from pathlib import Path

LINE = (
    "Sorry I'm late — my badge wouldn't scan, so security let me in "
    "only after I named the meeting room that smells like burnt popcorn."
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
    # characters, not only whitespace, exactly one line.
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
