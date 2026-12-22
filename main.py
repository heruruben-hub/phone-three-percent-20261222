# SPDX-License-Identifier: MIT
"""Write one original one-line comedy entry for a phone at 3% battery."""

import os
from pathlib import Path

ENTRY = (
    "At 3%, I'm basically a candle with your photos: flickering, "
    "sentimental, and about to leave you alone with your thoughts."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise ValueError("Entry must contain 1 to 140 non-blank characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line")

    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
