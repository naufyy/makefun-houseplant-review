#!/usr/bin/env python3
"""The Quarter Turn.

A houseplant's one-line performance review of its caretaker, written in
the plant's own voice: it asked for sun and got a quarter turn instead.
The program writes the single winning line to /output/entry.txt.

The line was picked by a two-stage proxy tournament (Groq bracket, then a
Z.ai final that tied it with the runner-up): plant voice first, then comic
timing, originality and economy.
"""

from pathlib import Path

ENTRY = (
    "I asked for sun. "
    "You rotated me a quarter turn and called it a renovation."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
