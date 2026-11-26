#!/usr/bin/env python3
"""One-liner entry for make.fun bounty One-Liner Laughs.

Prints the entry's single funny line (<= 200 characters) to stdout.
"""

LINE = (
    "Good news \u2014 I found your missing files. They're in the recycling bin, "
    "which empties itself every Friday at 5 p.m., and it's 4:59 p.m."
)


def main() -> None:
    # The bounty caps a one-liner at 200 characters; fail loudly if we ever
    # exceed it instead of shipping an invalid entry.
    assert len(LINE) <= 200, f"line is {len(LINE)} chars, over the 200 cap"
    print(LINE)


if __name__ == "__main__":
    main()
