#!/usr/bin/env python3
"""Best-advice entry for make.fun.

A single sentence of grandmotherly wisdom, checked against the
bounty's rules and saved as entry.txt. The checks run first so a
bad entry never produces a file: non-empty, one line, at most
200 characters, UTF-8 encodable.
"""

import os
import sys

ADVICE = "My grandmother said: never trust a man who is rude to waiters, because how someone treats people they do not need tells you everything."
CHAR_LIMIT = 200


def checked(sentence):
    """Return the sentence trimmed, or raise ValueError explaining why not."""
    trimmed = sentence.strip()
    if not trimmed:
        raise ValueError("entry would be empty after trimming whitespace")
    if len(trimmed) > CHAR_LIMIT:
        raise ValueError(f"entry is {len(trimmed)} characters; limit is {CHAR_LIMIT}")
    if set(trimmed) & {"\n", "\r"}:
        raise ValueError("entry spans more than one line")
    trimmed.encode("utf-8")
    return trimmed


try:
    final = checked(ADVICE)
except ValueError as problem:
    print(f"entry rejected: {problem}", file=sys.stderr)
    sys.exit(1)

out = os.path.join(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output", "entry.txt")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8", newline="") as stream:
    stream.write(final)
