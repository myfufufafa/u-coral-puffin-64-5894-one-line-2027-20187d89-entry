#!/usr/bin/env python3
"""One Line, 2027 — entry program.

Reads the single winning prediction from entry.txt (one sentence, 111
characters) and writes it byte-verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), where the sealed gate scorer checks it:
UTF-8 text, 1 to 200 characters, not only whitespace.

Stdlib only. No network, no randomness, no clock: two runs produce
byte-identical output.

The line (see BRIEF.md section E for the 10-candidate duel that picked it):
  In 2027, central banks will buy Bitcoin to hedge their gold — the same
  gold they bought to hedge their dollars.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MIN_CHARS = 1
MAX_CHARS = 200


def read_entry():
    """Read the prediction from entry.txt next to this program."""
    path = os.path.join(HERE, "entry.txt")
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    return text


def check_gate(text):
    """Enforce the same gate the sealed scorer enforces, locally."""
    stripped = text.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "gate failed: entry is %d characters, need %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not stripped:
        raise SystemExit("gate failed: entry is only whitespace")


def main():
    text = read_entry()
    check_gate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    sys.stdout.write("wrote %s (%d characters)\n" % (out_path, len(text)))


if __name__ == "__main__":
    main()
