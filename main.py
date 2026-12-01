#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting -- make.fun entry.

Writes one line, the funniest excuse for skipping a meeting, to
/output/entry.txt, then self-checks it against the competition gate
from RULES.txt: UTF-8 text, 1 to 140 characters, a single line, and
not only whitespace.
"""

import os
import sys

ENTRY = (
    "Sorry, can't make it \u2014 I booked a meeting with myself to avoid "
    "this meeting, and I refuse to cancel on me."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_check(text):
    """Mirror of the official gate in RULES.txt."""
    if not isinstance(text, str):
        return False, "not text"
    if not (1 <= len(text) <= 140):
        return False, "length %d outside 1-140" % len(text)
    if text.strip() == "":
        return False, "only whitespace"
    if "\n" in text or "\r" in text:
        return False, "more than one line"
    if text != text.strip():
        return False, "leading or trailing whitespace"
    # Judge criterion 1: the line must really be an excuse for skipping
    # a meeting, so it has to name the meeting being skipped.
    if "meeting" not in text.lower():
        return False, "does not name the meeting it skips"
    text.encode("utf-8")
    return True, "ok"


def main():
    ok, reason = gate_check(ENTRY)
    if not ok:
        print("gate FAIL: %s" % reason, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    ok, reason = gate_check(written)
    print("entry (%d chars): %s" % (len(written), written))
    print("gate: %s (%s)" % ("PASS" if ok else "FAIL", reason))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
