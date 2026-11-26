#!/usr/bin/env python3
"""Copy the excuse line from entry.txt to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only: the grader image has no third-party libraries, so this
program imports nothing beyond the standard library.

The copy is verified byte-identical (SHA-256) before exiting, and the
text is checked against the competition gate: UTF-8, 1 to 200
characters, not only whitespace.
"""

import hashlib
import os
import sys


def sha256_hex(data: bytes) -> str:
    """Return the lowercase hex SHA-256 of data."""
    return hashlib.sha256(data).hexdigest()


def entry_path() -> str:
    """Return the path of entry.txt sitting next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def output_path() -> str:
    """Return the destination path from $MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def read_entry() -> bytes:
    """Read the raw bytes of entry.txt."""
    with open(entry_path(), "rb") as f:
        return f.read()


def validate_entry(data: bytes) -> str:
    """Decode and check the entry text against the competition gate.

    Returns the decoded text, or raises ValueError with a message
    describing why the entry is invalid.
    """
    text = data.decode("utf-8")
    if not text.strip():
        raise ValueError("entry.txt is empty or whitespace only")
    if not 1 <= len(text) <= 200:
        raise ValueError(
            f"entry text is {len(text)} characters, must be 1-200"
        )
    if "\n" in text.strip():
        raise ValueError("entry text must be a single line")
    return text


def copy_entry(data: bytes, dst_path: str) -> None:
    """Write data to dst_path, creating the output directory if needed."""
    os.makedirs(os.path.dirname(dst_path), exist_ok=True)
    with open(dst_path, "wb") as f:
        f.write(data)


def verify_copy(data: bytes, dst_path: str) -> None:
    """Re-read the copy and confirm it is byte-identical to the source."""
    with open(dst_path, "rb") as f:
        copied = f.read()
    if copied != data:
        raise ValueError("copied entry.txt does not match the source")


def main() -> int:
    try:
        data = read_entry()
        validate_entry(data)
        dst_path = output_path()
        copy_entry(data, dst_path)
        verify_copy(data, dst_path)
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"copied entry.txt ({len(data)} bytes, "
          f"sha256 {sha256_hex(data)}) to {dst_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
