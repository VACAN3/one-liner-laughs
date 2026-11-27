#!/usr/bin/env python3
"""One-liner entry for make.fun bounty One-Liner Laughs.

Writes the entry's single funny line (<= 200 characters) to
/output/entry.txt, as the bounty gate requires. The gate scores
/output/entry.txt (UTF-8, 1-200 chars); printing to stdout alone
fails the gate, so the file write is the entry itself.
"""

from pathlib import Path

LINE = (
    "Good news \u2014 I found your missing files. They're in the recycling bin, "
    "which empties itself every Friday at 5 p.m., and it's 4:59 p.m."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The bounty caps a one-liner at 200 characters; fail loudly if we ever
    # exceed it instead of shipping an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, outside 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
