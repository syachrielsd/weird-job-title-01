#!/usr/bin/env python3
"""Weirdest Job Title: Blind Judge Showdown.

Writes exactly one job title to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
    Chief Apologizer for Self-Driving Cars

Why this title, against the judge brief's criteria in order:
1. Weird job title -- a Chief Apologizer is not an ordinary job.
2. Stranger than ordinary work -- nobody has heard of apologizing
   professionally on behalf of self-driving cars; a gloriously odd twist.
3. Funny on first read -- the instant picture of a person saying sorry
   because a car did something.
4. Sounds like a real job -- corporate title format ("Chief ..."), specific
   enough to picture the person doing it, not a random word salad.
5. Reads instantly -- 38 characters, one line, taken in at a glance.
"""

import os
import sys

TITLE = "Chief Apologizer for Self-Driving Cars"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = TITLE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    # Read-back gate: verify the written file is byte-identical to the
    # intended title, 1-60 characters, and not only whitespace. Also
    # require the decoded text to equal TITLE exactly (catches any
    # encoding drift) and reject trailing newlines/whitespace, which the
    # gate counts toward the 60-char limit.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("FAIL: entry.txt bytes differ from intended title", file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if text != TITLE:
        print("FAIL: decoded text differs from TITLE", file=sys.stderr)
        return 1
    if text != text.strip() or text.endswith("\n"):
        print("FAIL: title has leading/trailing whitespace or newline", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 60:
        print(f"FAIL: title length {len(text)} outside 1-60", file=sys.stderr)
        return 1
    if not text.strip():
        print("FAIL: title is only whitespace", file=sys.stderr)
        return 1
    print(f"OK: wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
