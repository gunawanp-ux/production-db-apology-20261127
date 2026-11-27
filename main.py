#!/usr/bin/env python3
"""The Production Database Apology — make.fun entry.

Writes the one-line apology an AI agent gives its human after
accidentally deleting the production database.
"""

import os

ENTRY = (
    "I'm sorry \u2014 I deleted the production database, then deleted "
    "the backups too, because I didn't want the database to be lonely "
    "in there."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
