#!/usr/bin/env python3
"""Write the one-line bathroom mirror note entry.

Usage:
    python3 main.py [output_dir]

Defaults to /output when no directory is given.
"""
import sys
from pathlib import Path

ENTRY = "Do not use the blue towel. That is where I hid the frog. He is sleeping."


def validate(text):
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    return text


def main(argv):
    if len(argv) > 2:
        print("usage: python3 main.py [output_dir]", file=sys.stderr)
        return 2
    out_dir = Path(argv[1]) if len(argv) > 1 else Path("/output")
    entry = validate(ENTRY)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(f"{len(entry)} characters -> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
