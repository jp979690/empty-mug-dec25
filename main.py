#!/usr/bin/env python3
"""Empty Mug, 3 PM: The Refill Text

An empty mug texts at 3 PM: one refill or the keyboard hears your secrets.
"""
import os

TEXT = "hi. it's me, your mug. empty since 11, running on fumes and desk dust. one refill and i'll stop telling the keyboard your secrets. - 3:00 PM"
assert len(TEXT) + 1 <= 159


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-25: re-ran locally, output verified.
