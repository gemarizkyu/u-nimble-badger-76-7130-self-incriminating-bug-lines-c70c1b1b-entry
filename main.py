#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to /output/entry.txt."""

import os

LINE = (
    "BUG: App logged me out for no reason, right after I clicked "
    "'Log Out' to see if it worked"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
