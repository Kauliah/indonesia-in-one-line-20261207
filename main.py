#!/usr/bin/env python3
"""Indonesia in One Line — entry program.

Writes a single vivid line promoting Indonesia to /output/entry.txt.
The line is fixed text: one concrete moment (sunrise on the rim of
Mount Bromo) that makes a first-time reader want to book a flight.
Stdlib only, deterministic, no network, no input files. The gate allows
1-280 characters; this line is 160, a single line with no newline.
"""

import os

LINE = (
    "Stand on the rim of Mount Bromo at sunrise, sulphur smoke curling "
    "from the crater at your feet, and you'll know why Indonesia is worth "
    "every hour of the flight."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars, must be 1-280"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
