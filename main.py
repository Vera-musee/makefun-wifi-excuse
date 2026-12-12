"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes the line to <output_dir>/entry.txt. Standard library only,
no network, no randomness, fully deterministic.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I dropped — your neighbor's microwave was telling the "
    "whole street about your 47 open tabs and I got embarrassed."
)


def main() -> None:
    stripped = LINE.strip()
    if not stripped or len(stripped) > 140 or "\n" in stripped:
        raise ValueError("line must be one line of 1-140 characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
