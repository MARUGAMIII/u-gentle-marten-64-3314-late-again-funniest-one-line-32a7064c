"""Late Again: Funniest One-Line Excuse (make.fun).

Writes the one-line excuse for being late to work to
/output/entry.txt, exactly as the competition gate requires: UTF-8
text, 1 to 159 characters, not only whitespace, a single line, ASCII
only, no trailing newline.

The excuse is a fixed constant: the program is fully deterministic
and writes byte-identical output on every run.
"""

import os
import sys

ENTRY = (
    "My key fob died and my spare key is locked in the car, "
    "so I spent the morning solving a riddle I set myself."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> str | None:
    """Return an error message if the entry fails the gate, else None."""
    if not (1 <= len(entry) <= 159):
        return f"gate fail: entry is {len(entry)} chars, must be 1-159"
    if not all(ord(ch) < 128 for ch in entry):
        return "gate fail: entry is not ASCII"
    if "\n" in entry or "\r" in entry:
        return "gate fail: entry is not a single line"
    if any(ord(ch) < 32 for ch in entry):
        return "gate fail: entry contains control characters"
    if entry != entry.strip():
        return "gate fail: entry has leading/trailing whitespace"
    if "  " in entry:
        return "gate fail: entry has consecutive spaces"
    if entry.count(".") != 1 or not entry.endswith("."):
        return "gate fail: entry is not exactly one sentence"
    return None


def write_entry(entry: str) -> str | None:
    """Write the entry to OUTPUT_PATH and verify it on disk.

    Returns an error message on failure, else None. The file holds
    exactly the entry, byte for byte, with no trailing newline.
    """
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="ascii", newline="") as f:
        f.write(entry)
    # Read back what was written: the file on disk must be byte for
    # byte the entry, or the run has failed even though the write
    # returned.
    with open(OUTPUT_PATH, "rb") as f:
        data = f.read()
    if data != entry.encode("ascii"):
        return "gate fail: written file does not match entry"
    if len(data) != len(entry):
        return "gate fail: written file has wrong byte length"
    return None


def main() -> int:
    # Self-check the gate before writing: the entry must be valid, or
    # the program must fail loudly instead of shipping a bad file.
    err = validate(ENTRY)
    if err is not None:
        print(err, file=sys.stderr)
        return 1

    err = write_entry(ENTRY)
    if err is not None:
        print(err, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
