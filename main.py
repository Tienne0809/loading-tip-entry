#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins -- entry program.

Writes one loading-screen tip for surviving everyday adult life to
/output/entry.txt. The tip is a fixed, hand-written sentence: no
randomness, no network, no input files, so every run produces the
identical output.
"""
import os

TIP = (
    "Tip: Date your leftovers, so future you throws them out on "
    "evidence, not hope and one brave sniff."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TIP + "\n")


if __name__ == "__main__":
    main()
