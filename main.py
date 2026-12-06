#!/usr/bin/env python3
"""Last Slice, One Line — entry for the make.fun competition.

The whole entry is one line, spoken by the last slice of pizza left
in the box that nobody took. This program validates the line against
the 140-character cap, writes it to /output/entry.txt (the file the
grader reads), and prints it to stdout.
"""

import os
import sys

LINE = "They took my brothers one by one and called it sharing. I sit here cooling, crust hardening — still warm enough to be wanted."
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Raise ValueError if the line cannot pass the gate."""
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over the {MAX_CHARS} cap")


def main() -> int:
    # The line is the entry: one slice, one breath, under the cap.
    try:
        validate(LINE)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local runs without a writable /output still print the line.
        pass
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
