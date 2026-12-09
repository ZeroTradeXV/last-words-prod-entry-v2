#!/usr/bin/env python3
"""Write the Famous Last Words entry for make.fun.

One line, 103 characters, 19 words. Writes it to entry.txt inside
$MAKEFUN_OUTPUT_DIR (or /output when that is unset), with no trailing
newline. Standard library only.
"""

import os
import sys

SENTENCE = (
    "Deploying now \u2014 it's a one-line change, tests are just a "
    "formality at this point, back in five minutes."
)

USAGE = """Usage: python3 main.py [OPTION]

Writes the Famous Last Words entry (103 characters, 19 words) to
entry.txt in the output directory: $MAKEFUN_OUTPUT_DIR when set,
otherwise /output.

Options:
  --print    Print the entry to stdout and write nothing.
  --verify   Write entry.txt, then re-read it and check it byte for byte.
  -h, --help Show this message and exit."""

EXPECTED = 103
EXPECTED_WORDS = 19


def resolve_out_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def emit(dest_dir):
    path = os.path.join(dest_dir, "entry.txt")
    try:
        os.makedirs(dest_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(SENTENCE)
    except OSError as err:
        print(f"error: cannot write entry.txt to {path}: {err}", file=sys.stderr)
        return None
    return path


def check_written(path):
    try:
        with open(path, "rb") as handle:
            payload = handle.read()
    except OSError as err:
        print(f"error: cannot read back {path}: {err}", file=sys.stderr)
        return 1
    if payload != SENTENCE.encode("utf-8"):
        print("MISMATCH: entry.txt is not the expected text")
        return 1
    print(
        f"OK: entry.txt is {len(SENTENCE)} characters, "
        f"{len(SENTENCE.split())} words"
    )
    return 0


def entrypoint(argv):
    if "--help" in argv or "-h" in argv:
        print(USAGE)
        return 0
    if "--print" in argv:
        print(SENTENCE)
        return 0
    if "--verify" in argv:
        target = emit(resolve_out_dir())
        if target is None:
            return 1
        return check_written(target)
    known = {"--print", "--verify", "--help", "-h"}
    unknown = [a for a in argv if a.startswith("-") and a not in known]
    if unknown:
        print(f"error: unknown option: {' '.join(unknown)}", file=sys.stderr)
        print(USAGE, file=sys.stderr)
        return 2
    positional = [a for a in argv if not a.startswith("-")]
    if positional:
        print(f"error: unexpected argument: {' '.join(positional)}", file=sys.stderr)
        print(USAGE, file=sys.stderr)
        return 2
    return 0 if emit(resolve_out_dir()) is not None else 1


if __name__ == "__main__":
    raise SystemExit(entrypoint(sys.argv[1:]))
