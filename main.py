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


def _explicit_output_path():
    """Return the ENTRY_OUTPUT value when one is set, else None."""
    return os.environ.get("ENTRY_OUTPUT")


def _directory_output_path():
    """Return entry.txt under OUTPUT_DIR/MAKEFUN_OUTPUT_DIR when set.

    OUTPUT_DIR is checked first; MAKEFUN_OUTPUT_DIR is the fallback.
    Returns None when neither variable names a directory.
    """
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    return None


def resolve_output_path():
    """Pick where the entry goes.

    An explicit ENTRY_OUTPUT wins; otherwise a directory from
    OUTPUT_DIR or MAKEFUN_OUTPUT_DIR is used; otherwise the
    default path applies.
    """
    explicit = _explicit_output_path()
    if explicit:
        return explicit
    from_directory = _directory_output_path()
    if from_directory:
        return from_directory
    return DEFAULT_PATH


def _ensure_parent_dir(path):
    """Create the parent directory of path when one is present."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)


def _write_text(path, text):
    """Write the entry text to path with LF newlines, no trailing newline."""
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def _apply_output_mode(path):
    """Set the output file mode to 0644 so the grader can read it."""
    os.chmod(path, 0o644)


def write_entry(path, text):
    """Write the entry text to path and set its mode to 0644."""
    _ensure_parent_dir(path)
    _write_text(path, text)
    _apply_output_mode(path)


def _read_output_bytes(path):
    """Read the written file back as raw bytes for comparison."""
    with open(path, "rb") as handle:
        return handle.read()


def _assert_bytes_match(actual, expected):
    """Fail unless the bytes on disk are exactly the expected bytes."""
    if actual != expected:
        raise SystemExit("verification failed: output differs from entry text")


def verify_entry(path, text):
    """Read the file back and fail unless it is byte-identical."""
    actual = _read_output_bytes(path)
    _assert_bytes_match(actual, text.encode("utf-8"))


def main():
    """Build the entry, write it out, and verify the result."""
    text = build_entry()
    path = resolve_output_path()
    write_entry(path, text)
    verify_entry(path, text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
