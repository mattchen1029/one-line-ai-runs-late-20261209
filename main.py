#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short excuse to /output/entry.txt (gate: 1-140 chars).
"""

import os

LINE = "Sorry I'm late — I updated overnight, and the new me needed onboarding first."


def main():
    # Keep the entry inside the gate: 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry out of gate range"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
