#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single-line excuse for being late to work to the entry file
($MAKEFUN_OUTPUT_DIR/entry.txt, default /output/entry.txt) and prints
exactly the same line to stdout. Standard library only, deterministic.
"""

import os

EXCUSE = (
    "I got stuck behind a funeral procession for a man I'd never met, "
    "and it felt rude to overtake."
)


def validated_excuse() -> str:
    """Return the excuse, refusing to ship anything outside the gate."""
    if not 1 <= len(EXCUSE) <= 159:
        raise ValueError(f"excuse is {len(EXCUSE)} chars, must be 1-159")
    if EXCUSE != EXCUSE.strip() or "\n" in EXCUSE:
        raise ValueError("excuse must be a single clean line")
    return EXCUSE


def main() -> int:
    line = validated_excuse()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
