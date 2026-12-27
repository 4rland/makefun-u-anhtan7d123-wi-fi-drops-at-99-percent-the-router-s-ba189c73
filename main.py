#!/usr/bin/env python3
"""Write the router's one-line excuse for dropping a download at 99%."""

import os

LINE = (
    "I stopped at 99% because I enjoy being needed — "
    "finish that download and I'm just furniture with blinking lights."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
