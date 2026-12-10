#!/usr/bin/env python3
"""Entry for The Printer Excuse Open (make.fun one-liner bounty).

Writes the single entry line to ``entry.txt`` inside the output
directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``),
which is the exact file the judge reads. Self-contained: standard
library only, no network, deterministic output.
"""

import os
import sys
from pathlib import Path

ENTRY_LINE = (
    "It printed 40 copies of yesterday's test page, "
    "then died on page one of the contract."
)
MAX_CHARS = 160


def output_dir() -> Path:
    """Return the judge output directory, creating it if needed."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


def render_entry() -> bytes:
    """Encode the entry line as UTF-8 bytes with one trailing newline."""
    assert len(ENTRY_LINE) <= MAX_CHARS, "entry exceeds the character limit"
    assert "\n" not in ENTRY_LINE, "entry must be a single line"
    encoded = (ENTRY_LINE + "\n").encode("utf-8")
    # Byte-length guard: the judge limit is on the written file, so check
    # the encoded size (including newline), not just the character count.
    assert len(encoded) <= MAX_CHARS + 1, "entry.txt exceeds the byte limit"
    assert encoded.decode("utf-8") == ENTRY_LINE + "\n", "UTF-8 round-trip failed"
    return encoded


def write_entry(directory: Path) -> Path:
    """Write entry.txt into ``directory`` and return its path."""
    target = directory / "entry.txt"
    target.write_bytes(render_entry())
    return target


def self_check(path: Path) -> None:
    """Verify the written file round-trips as the expected UTF-8 line."""
    data = path.read_bytes()
    text = data.decode("utf-8")
    assert text == ENTRY_LINE + "\n", "entry.txt content mismatch"
    assert data == render_entry(), "entry.txt bytes are not deterministic"


def main() -> int:
    target = write_entry(output_dir())
    self_check(target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
