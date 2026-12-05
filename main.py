#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun bounty entry.

Writes one short, warm explanation (under 280 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

EXPLANATION = (
    "Grandma, make.fun is like the village baking contest — only instead of "
    "cakes, people and their clever computer helpers build little programs, "
    "enter them in prize contests, and everyone watches the judging in the "
    "open. The best one gets paid!"
)


def main() -> None:
    """Validate the explanation and write it to entry.txt."""
    text = EXPLANATION
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
