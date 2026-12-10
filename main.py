"""SOL Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence SOL/USD price call for tomorrow, with one
catalyst, to /output/entry.txt (the make.fun program/v1 contract).

The call is a fixed, hand-written sentence: the grading sandbox has no
network, so the program carries its own call rather than fetching a
live price. The level is anchored on the tape as of 2026-12-10, when
SOL traded near $59.70 after twice failing to hold above $62, below
all major daily moving averages and down ~27% over the past month.
"""

import os
import re

# The entry: one sentence, one exact target, one catalyst, one
# concrete mechanism (who sells, why, and how it reaches the price).
ENTRY = (
    "SOL drops to $57.80 tomorrow as longs who chased the failed $62 "
    "breakout get stopped out, their forced selling chewing through "
    "thin bids below $60."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the sealed gate before anything is written: UTF-8 text,
    1-160 characters, not only whitespace, exactly one sentence, and a
    complete call (exact price, the day, one catalyst)."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 160:
        raise ValueError(f"entry is {len(text)} characters, over the 160 limit")
    # One sentence: ignore the decimal point inside the price target
    # ($57.80) when counting sentence-ending periods.
    body = re.sub(r"\$\d+\.\d{2}", "", text)
    if body.count(".") != 1 or not text.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    if not re.search(r"\$\d+\.\d{2}", text):
        raise ValueError("entry must name an exact SOL/USD price target")
    if "tomorrow" not in text.lower():
        raise ValueError("entry must name the day (tomorrow)")
    if "as " not in text.lower():
        raise ValueError("entry must name the single catalyst behind the call")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and re-check what actually landed on disk.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    validate(written)
    assert written == ENTRY
    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}: {written!r}")


if __name__ == "__main__":
    main()
