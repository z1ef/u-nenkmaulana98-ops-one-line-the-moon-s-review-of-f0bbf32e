#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — make.fun entry.

Writes exactly one line (at most 140 characters) to /output/entry.txt:
the Moon, after four billion years of pulling Earth's tides, reviews
the one species that finally looked back — and what it does with a laser.
"""

import os

LINE = (
    "I pulled your tides for four billion years, and the first species "
    "to look back now aims a laser at my eye and calls it astronomy."
)


def main():
    # Gate self-check (kit RULES.txt): 1–140 characters, exactly one line.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly one line.
    # The line is 129 characters, under the 140-character gate.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
