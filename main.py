#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes one horoscope line (<=159 characters) to /output/entry.txt.
Python 3.13 stdlib only; no network, no clock, no randomness.
"""
import os

LINE = "Gemini: the intern will fix in one afternoon the bug your team has owned for two years \u2014 and close the ticket you were saving for your promotion."

def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 159 characters.
    assert 1 <= len(LINE) <= 159, "line outside the 1-159 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
