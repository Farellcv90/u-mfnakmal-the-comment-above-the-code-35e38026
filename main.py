#!/usr/bin/env python3
"""Writes the one-line comment entry for make.fun's
"The Comment Above the Code" bounty to /output/entry.txt."""

import os

ENTRY = "The only backup of this database is a screenshot on the CTO's phone."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
