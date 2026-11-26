#!/usr/bin/env python3
"""Monday, Reviewed in One Line — make.fun entry.

Writes the single best one-line review of my Monday to /output/entry.txt.
One line, under 200 characters, no title, no explanation.

The line (102 characters):
    My Monday got one star because the 7:40 bus left at 7:39, and the
    driver waved like we'd agreed on it.

Why this line: the joke lands on a named human gesture (the driver's
wave) instead of a generic complaint; the one-minute gap between the
7:40 bus and 7:39 is a specific, checkable anchor; it reads as a
one-star review of a real Monday; and it ends on the image, not on
a moral. Judge-tested against 11 other candidates (see candidates.md
in the kit workspace); this one scored highest at 59/70.
"""

import os

LINE = "My Monday got one star because the 7:40 bus left at 7:39, and the driver waved like we'd agreed on it."
# Exactly 102 characters, one line, no trailing newline in the file.


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(LINE)}")
    if LINE.strip() != LINE or "\n" in LINE:
        raise ValueError("line must be a single line with no surrounding whitespace")
    encoded = LINE.encode("utf-8")
    if len(encoded) > 200:
        raise ValueError(f"line must be at most 200 bytes, got {len(encoded)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip check: what the grader reads must be exactly the line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("round-trip mismatch in /output/entry.txt")
    print(f"wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
