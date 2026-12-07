#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain.

Writes a single deadpan excuse line to a file and verifies the
bytes on disk match the entry exactly.
"""

import os
import sys

FIRST = "The workers took a lunch break and the queue backed up."
SECOND = "They are processes. They do not eat."
THIRD = "Lunch has been rolled back to never."

DEFAULT_PATH = "/output/entry.txt"


def build_entry():
    """Join the three sentences into the one-line entry text."""
    return " ".join((FIRST, SECOND, THIRD))


def resolve_output_path():
    """Pick where the entry goes.

    An explicit ENTRY_OUTPUT wins; otherwise a directory from
    OUTPUT_DIR or MAKEFUN_OUTPUT_DIR is used; otherwise the
    default path applies.
    """
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    return DEFAULT_PATH


def write_entry(path, text):
    """Write the entry text to path and set its mode to 0644."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def verify_entry(path, text):
    """Read the file back and fail unless it is byte-identical."""
    with open(path, "rb") as handle:
        actual = handle.read()
    if actual != text.encode("utf-8"):
        raise SystemExit("verification failed: output differs from entry text")


def main():
    """Build the entry, write it out, and verify the result."""
    text = build_entry()
    path = resolve_output_path()
    write_entry(path, text)
    verify_entry(path, text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
