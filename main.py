#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one line - the excuse a developer blurts out the instant the
production database is gone - to /output/entry.txt.
"""

import os

ENTRY = "The tab said staging! ...okay, staging on the production host, and my resignation letter is already in drafts, unsent, trembling."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
