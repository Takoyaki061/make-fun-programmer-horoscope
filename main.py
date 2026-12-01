#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single horoscope line for a programmer to /output/entry.txt.
The line was picked from 7 brainstormed candidates by critique against the
kit's judge criteria: real horoscope voice, a surprise self-own, and no
stock programmer jokes.
"""

LINE = (
    "Mercury clears a path for honest conversation \u2014 so go ahead, "
    "ask in standup who wrote this, and enjoy learning it was you."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
