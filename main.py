#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out (make.fun entry).

Writes the entry line to /output/entry.txt. The competition gate
requires UTF-8 text of 1 to 140 characters, not only whitespace.

Usage:
    python3 main.py            # write the entry to /output/entry.txt
    python3 main.py --check    # validate the line without writing

Standard library only, deterministic, no network.
"""

import argparse
import os
import sys

LINE = (
    "Bitcoin: 21M supply, ETF inflows and falling real yields reprice "
    "scarcity faster than gold \u2014 if flows reverse, volatility is the risk."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> list[str]:
    """Return a list of gate failures; empty means the line is valid."""
    problems: list[str] = []
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        problems.append("entry must not be only whitespace")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument(
        "--check", action="store_true",
        help="validate the line without writing it",
    )
    args = parser.parse_args(argv)

    text = LINE.strip()
    problems = validate(text)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1

    print(
        f"entry OK: {len(text)} chars, "
        f"{len(text.encode('utf-8'))} bytes, single line"
    )
    if args.check:
        return 0

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote entry to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
