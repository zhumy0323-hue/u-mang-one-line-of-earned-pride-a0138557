#!/usr/bin/env python3
"""One Line of Earned Pride — make.fun entry generator.

Writes a single line (1-240 characters) to /output/entry.txt:
a quiet, earned moment of pride for someone in a concrete scene.
Standard library only, no network, no randomness: two runs produce
byte-identical output.
"""

import os

ENTRY = (
    "After thirty years of mopping the same school hallway at night, "
    "the janitor watched his daughter cross its graduation stage, "
    "and stood a little straighter in his worn uniform, saying nothing at all."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Validate the entry against the bounty rules before writing.
    assert 1 <= len(ENTRY) <= 240, f"entry length {len(ENTRY)} out of range 1-240"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)  # one line, no trailing newline

    # Read back and verify what was actually written.
    with open(OUTPUT_PATH, "rb") as f:
        data = f.read()
    assert data == ENTRY.encode("utf-8"), "written bytes differ from entry"
    assert 1 <= len(data.decode("utf-8")) <= 240, "written length out of range"


if __name__ == "__main__":
    main()
