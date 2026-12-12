#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest restart popup line to /output/entry.txt.
"""

import os

LINE = (
    "Restart required to install updates: yes, right now, with 40 unsaved "
    "tabs open — no, 'Remind me later' is just me scheduling our next argument."
)


def main() -> None:
    # Self-check before writing (revision: verify the gate limits locally
    # so a failed check never reaches submission).
    # Gate: /output/entry.txt must be UTF-8 text of 1-199 characters,
    # not only whitespace, one line.
    assert LINE.strip(), "line must not be only whitespace"
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    assert "\n" not in LINE, "one line only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
