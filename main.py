#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Comment Above the Code".

Writes the one-line entry to ``entry.txt`` inside the output directory
(``/output`` by default, overridable via ``MAKEFUN_OUTPUT_DIR``).
The write is deterministic: the same bytes are produced on every run.
"""

import os

ENTRY = "// This only works because two bugs cancel each other out. Fix one and the other one ships."

# Bounty rule: the entry must be a single line of 1-200 UTF-8 characters.
MIN_LEN = 1
MAX_LEN = 200


def validate_entry(text: str) -> None:
    length = len(text)
    if not MIN_LEN <= length <= MAX_LEN:
        raise ValueError(
            f"entry must be {MIN_LEN}-{MAX_LEN} characters, got {length}"
        )


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
