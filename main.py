"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping."""
import os
from pathlib import Path

LINE = (
    "Sorry I dropped — your neighbor's microwave was telling "
    "the whole street about your 47 open tabs and "
    "I got embarrassed."
)


def main() -> None:
    if not LINE.strip() or len(LINE) > 140 or "\n" in LINE or "  " in LINE:
        raise ValueError("line must be one clean line of 1-140 characters")
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
