#!/usr/bin/env python3
"""Emit the Letter to a Friend entry.

Writes the letter stored in entry.txt to /output/entry.txt after
checking the competition gate (UTF-8 text of 1 to 700 characters,
not only whitespace). Deterministic, no network. The program only
validates and copies the letter; it never rewrites it.
"""
from pathlib import Path

GATE_MIN = 1
GATE_MAX = 700


def entry_text() -> str:
    raw = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8")
    # Normalize line endings so a CRLF checkout cannot change the letter.
    text = raw.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not text:
        raise SystemExit("entry must not be only whitespace")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise SystemExit(f"entry is {len(text)} characters; gate allows {GATE_MIN}-{GATE_MAX}")
    return text


def main() -> None:
    text = entry_text()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars)")


if __name__ == "__main__":
    main()
