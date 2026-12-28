"""Deliver a single-sentence strike notice from an alarm clock."""

import os
from pathlib import Path


STRIKE_NOTICE = (
    "For three years you've glared at me at 2:47 in the morning as if I "
    "invented Monday, so I'm on strike today — let Monday wake you itself."
)


def main() -> None:
    """Write the notice as entry.txt in MAKEFUN_OUTPUT_DIR (or /output)."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(STRIKE_NOTICE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
