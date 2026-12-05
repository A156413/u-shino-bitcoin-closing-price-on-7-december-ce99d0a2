#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun program/v1 entry.

Writes one short text to /output/entry.txt: exactly one exact Bitcoin
price in USD (the Binance BTC/USDT daily close on 7 December 2026) plus
one sentence of concrete reasoning behind that number. No range, no
second guess, no chart, no essay. The gate requires 1-240 UTF-8
characters, not only whitespace.

The call: after the 12% flush on 5 December to about $52,250, the first
repair leg retraces half of the sell-off. The drop ran from roughly
$59,400 down to $52,250 (about $7,150); its 50% retracement midpoint is
$52,250 + $7,150 / 2 = $55,825. Dip buyers step in at the flush low and
short covering carries the price back to that midpoint, which caps the
first repair leg into the 7 December close.
"""

import os
import sys

ENTRY_TEXT = (
    "$55,825. After the 12% flush to $52,250, dip buyers and short "
    "covering lift Bitcoin back to the 50% retracement of the sell-off, "
    "the midpoint capping the first repair leg into the 7 December close."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 240


def validate(text):
    """Gate check: UTF-8 text of 1-240 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry text must be a string")
    text.encode("utf-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry text must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    # Exactly one price call: "$55,825." opens the text; the "$52,250"
    # inside the reasoning sentence is the named flush level, not a
    # second call, so the text must hold exactly two "$" signs in total.
    if text.count("$") != 2:
        raise ValueError("entry text must hold exactly one price call")
    return text


def main():
    text = validate(ENTRY_TEXT)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # umask-independent: the grader collects /output as another user,
    # so the file must be readable by everyone (mode 0644).
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    # Mirror the same text next to this script for local inspection.
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w",
              encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(text)))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
