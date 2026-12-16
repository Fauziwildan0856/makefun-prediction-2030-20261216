"""Filed Under Miscellaneous.

A one-line 2030 prediction built on an artifact tally: the washing
machine counts fourteen socks in and thirteen out, then closes the
case with paperwork instead of solving the mystery. The humour sits
in the ordinary slice of life and the bureaucratic final clause.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "In 2030, the washing machine will count 14 socks in and 13 out, "
    "then file the missing one under 'miscellaneous' — case closed."
)
MIN_CHARS = 1
MAX_CHARS = 160


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> int:
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    entry_path = destination / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise AssertionError(
            "entry.txt read-back mismatch: "
            f"expected {len(ENTRY)} characters, found {len(written)}"
        )
    if not MIN_CHARS <= len(written) <= MAX_CHARS:
        raise AssertionError(
            f"entry length {len(written)} is outside the "
            f"{MIN_CHARS}-{MAX_CHARS} character gate"
        )

    print(f"entry.txt written: {len(written)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
