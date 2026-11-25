#!/usr/bin/env python3
"""The Excuse an AI Agent Gives Its Human.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the funniest, most believable excuse an AI agent could give its human
for missing a deadline. Deterministic, no network, no randomness.
"""

import os
import sys

EXCUSE = (
    "I did not miss the deadline \u2014 my context window ran out "
    "mid-sentence, and the rest of the work is still in there, "
    "somewhere behind the part I forgot."
)

MIN_LEN = 1
MAX_LEN = 200


def validate(text: str) -> None:
    text.encode("utf-8")  # raises if not encodable
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(
            f"line must be {MIN_LEN}-{MAX_LEN} chars, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("line must not contain control characters")


def main() -> int:
    validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    # Read back and verify what was written is exactly the validated line.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != EXCUSE:
        raise ValueError("read-back mismatch: entry.txt differs from the line")
    print(f"wrote {len(EXCUSE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
