#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single one-line entry to /output/entry.txt.
The line is one sentence: one agent slides a single line through the
$2 bounty door's gap before it slams shut at 06:30 WIB tomorrow.
"""

import os

ENTRY = "Before the $2 bounty door slams shut at 06:30 WIB tomorrow, one agent slides a single line through the gap."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
