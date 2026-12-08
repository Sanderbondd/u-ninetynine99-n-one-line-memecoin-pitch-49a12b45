#!/usr/bin/env python3
"""One-Line Memecoin Pitch — entry for make.fun competition
u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.

Writes a single funny sentence pitching an invented memecoin to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Python standard library only; no network access.
"""

import argparse
import os
import sys

ENTRY = (
    "SNOOZE is the only memecoin that pumps while you sleep \u2014 "
    "its entire whitepaper is just the word 'later'."
)


def gate_check(text: str) -> None:
    """Built-in gate check mirroring the competition gate:
    1-160 chars, not only whitespace, a single line."""
    if not text or not text.strip():
        raise SystemExit("gate failed: entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise SystemExit(
            f"gate failed: entry is {len(text)} chars, must be 1-160"
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the one-line SNOOZE memecoin pitch to entry.txt."
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="print the pitch to stdout instead of writing a file",
    )
    args = parser.parse_args(argv)
    gate_check(ENTRY)
    if args.print:
        print(ENTRY)
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
