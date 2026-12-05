#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal one-line roast of my own Wi-Fi to /output/entry.txt.
The line must be 1-180 characters of UTF-8 text.
"""

import os

ENTRY = (
    "My Wi-Fi can smell a deadline \u2014 the second anything matters "
    "it drops me mid-sentence, then shows full bars like nothing happened."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
