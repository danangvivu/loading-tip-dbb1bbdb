#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins — make.fun entry.

Writes one loading screen tip (a single sentence of at most 25 words)
to /output/entry.txt for the program/v1 harness.
"""
import os

ENTRY = (
    "Tip: reply 'per my last email' only after checking your last "
    "email — Karen forwards both to all 14 people at 9:01."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
