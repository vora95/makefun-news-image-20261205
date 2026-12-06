#!/usr/bin/env python3
"""Deliver the 5 December 2026 front page to the output directory.

The finished front page for Saturday 5 December 2026 lives in this
repository as entry.png (1024x1024). This program places an exact copy at
$MAKEFUN_OUTPUT_DIR/entry.png and checks the copy against the recorded
sha256 digest before it exits. Standard library only: no network access,
no clock reads, no randomness, so repeated runs write identical bytes.
"""

import hashlib, os, sys
from pathlib import Path

PAGE = Path(__file__).resolve().parent / "entry.png"
DIGEST = "e5d82b247e1a870d9f93ea04b2fb95234214eca7e964e039d6819d984e485280"


def deliver():
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not dest_dir:
        dest_dir = os.environ.get("OUTPUT_DIR") or "/output"
    folder = Path(dest_dir)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.png"
    target.write_bytes(PAGE.read_bytes())
    actual = hashlib.sha256(target.read_bytes()).hexdigest()
    if actual != DIGEST:
        print("sha256 mismatch: got %s, expected %s" % (actual, DIGEST),
              file=sys.stderr)
        return 1
    size = target.stat().st_size
    print("wrote %s (%d bytes, sha256 %s)" % (target, size, actual))
    return 0


if __name__ == "__main__":
    sys.exit(deliver())
