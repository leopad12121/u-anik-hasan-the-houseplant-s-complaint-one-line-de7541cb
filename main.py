#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes one one-line text message from a thirsty houseplant to its owner
after a week without water to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output``).

Python 3.13 standard library only, no network, deterministic: the same
line every run.
"""

import os
from pathlib import Path

LINE = (
    "Seven days, no water. My leaves crunch like cornflakes — and you "
    "just posted a plant-care reel."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"line is {len(text)} characters, must be 1-140")
    if not text.strip() or "\n" in text:
        raise SystemExit("line must be a single non-blank line")
    if len(text.split()) > 20:
        raise SystemExit("line must be at most 20 words")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
