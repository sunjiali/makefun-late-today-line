#!/usr/bin/env python3
"""Write one funny late-today line to entry.txt."""
import os
from pathlib import Path

FRAGMENTS = (
    "I was lint-rolling ",
    "the second cat ",
    "my cat shed onto ",
    "my black shirt, ",
    "and the haunted twin ",
    "kept winning.",
)

def build_line(parts):
    """Join fragments into one clean single line."""
    line = "".join(parts).strip()
    return " ".join(line.split())

def validate(line):
    """Check the one-line entry rules before writing."""
    assert line, "line must not be empty"
    assert "\n" not in line, "line must be single-line"
    assert "  " not in line, "line must not contain double spaces"
    assert 1 <= len(line) <= 200, "line length must be 1-200 characters"
    assert line.endswith("."), "line must end with a full stop"
    return line

def main():
    line = validate(build_line(FRAGMENTS))
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
