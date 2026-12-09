#!/usr/bin/env python3
"""Entry writer for the make.fun bounty "Famous Last Words Before Prod Breaks" (u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01).

Running this program writes the entry text to entry.txt inside the
output directory: /output by default, or $MAKEFUN_OUTPUT_DIR when set.
Python standard library only.
"""

import os
import sys

TEXT = "Deploying now — it's a one-line change, tests are just a formality at this point, back in five minutes."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


def verify():
    """Re-read the written entry.txt and check it against TEXT, byte for byte."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "rb") as fh:
        written = fh.read()
    ok = written == TEXT.encode("utf-8")
    print(f"{'OK' if ok else 'MISMATCH'}: entry.txt is {len(TEXT)} characters, {len(TEXT.split())} words")
    return 0 if ok else 1


if __name__ == "__main__":
    if "--print" in sys.argv:
        print(TEXT)
        raise SystemExit(0)
    if "--verify" in sys.argv:
        main()
        raise SystemExit(verify())
    main()
