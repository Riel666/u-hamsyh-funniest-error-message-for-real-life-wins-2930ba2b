#!/usr/bin/env python3
"""Write one line for "Funniest Error Message for Real Life Wins" to /output/entry.txt.

The line is "The Dryer Denies Everything": a single-sentence error message for an everyday human problem, with a realistic error code. 131 characters,
inside the competition gate of 1-180 characters, plain UTF-8 text, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """Error 0xSOCK_404: One sock missing after laundry; the dryer denies everything and the matching sock has left no forwarding address."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
