#!/usr/bin/env python3
"""Write the umbrella's one-line excuse to the entry file."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I didn't vanish — the wind flipped me inside out, "
    "flashed my ribs to the whole street, and eloped with me "
    "while you insisted it was 'just a drizzle.'"
)


def validate(line: str) -> str:
    """Check the line against the competition gate before writing it."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(mark in line for mark in ("\n", "\r", "\t")):
        raise ValueError("entry must be a single line without tabs")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    lowered = line.lower()
    for marker in ("http://", "https://", "www."):
        if marker in lowered:
            raise ValueError("entry must not contain a link")
    for word in ("wind", "ribs", "eloped", "drizzle"):
        if word not in lowered:
            raise ValueError(f"entry is missing its umbrella detail: {word}")
    if not lowered.startswith("sorry, i "):
        raise ValueError("entry must speak in the umbrella's own first person")
    if "vanish" not in lowered:
        raise ValueError("entry must answer the vanishing charge")
    return line


def main() -> None:
    line = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
