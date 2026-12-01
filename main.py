#!/usr/bin/env python3
"""Entry for make.fun's "The Friday Afternoon Alibi".

Writes the one-line alibi to /output/entry.txt (the program/v1 grader
contract for this bounty). The line is 159 characters, inside the
brief's 1-160 character limit.
"""

import os

ENTRY = (
    "At 4:58 p.m. I backed up the production database over the "
    "production database; the restore is booked for Monday, so your "
    "data is simply taking the weekend off."
)


def write_entry(out_dir: str = "/output") -> str:
    """Write ENTRY to <out_dir>/entry.txt and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
