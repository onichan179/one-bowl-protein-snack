#!/usr/bin/env python3
"""One Bowl, Five Minutes: Best High-Protein Snack.

Writes one plain-text line to $OUTPUT_DIR/entry.txt.
Gate: one line, at most 180 characters, no title, no quotation
marks around the whole line, no explanation. Standard library only.
"""
import os

LINE = 'Greek yogurt, cottage cheese, chopped egg, cucumber, chili crisp, lemon, crushed peanuts: stir 60 seconds, eat from the bowl: ~35g protein, zero cooking, one spoon to wash.'
MAX_CHARS = 180

def validate(line):
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be one non-empty line")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        raise ValueError("no quotation marks around the whole line")

def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
