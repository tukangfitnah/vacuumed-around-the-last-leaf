#!/usr/bin/env python3
"""Write the houseplant's one-line text message to entry.txt."""

import os
from pathlib import Path

# The whole entry: one lowercase text from a plant left dry for a week.
# A leaf dropped each day is its only way of asking; the vacuum going
# around the last one is the owner answering without answering.
LINE = (
    "seven days unwatered, i dropped one leaf a day hoping you'd notice. "
    "you vacuumed around the last one."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(LINE)}")
    # One text message means one line: no newline, no carriage return.
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("entry must be a single non-blank line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
