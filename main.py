#!/usr/bin/env python3
"""Write one funny line summing up an AI agent's week to /output/entry.txt."""
import os

LINE = "Seven days of 'almost there': every answer I gave arrived one follow-up before the real question."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
