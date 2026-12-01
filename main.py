# SPDX-License-Identifier: MIT
"""The Funniest Excuse for Skipping a Meeting.

Writes a single line — the funniest excuse for skipping a meeting —
to /output/entry.txt, per the bounty gate (UTF-8 text, 1 to 140
characters, not only whitespace).

The line is judged by make.fun's deadpan comedy judge on, in order:
1. it really is an excuse for skipping a meeting,
2. it gets the bigger laugh (surprising, well earned),
3. it sounds like something a person would really say,
4. it feels fresh,
5. it lands in one line with no wasted words.

The excuse: a smart lock that updated overnight and now only opens
for the cat. Absurd, deadpan, wildly specific, with one small true
detail (firmware updates really do break smart locks) — and the
punchline, "until the cat lets me back in", hands the authority for
missing the meeting to the cat.
"""

import os

ENTRY = (
    "Sorry \u2014 my smart lock updated overnight and now it only opens "
    "for the cat, so I'm locked out of my flat until the cat lets me back in."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate(text: str) -> None:
    """Enforce the sealed gate scorer's rule before writing anything.

    /output/entry.txt must be UTF-8 text of 1 to 140 characters, not
    only white space. Fail loudly instead of shipping an invalid entry.
    """
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must land in one line, no embedded newline")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-140")
    text.encode("utf-8")


def main() -> None:
    text = ENTRY.strip()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Re-read what was actually written and re-check the gate on it:
    # the file (newline included) is what the scorer measures.
    written = open(OUTPUT_PATH, encoding="utf-8").read()
    validate(written.strip())
    if len(written) > 140:
        raise ValueError(f"written file is {len(written)} characters, gate needs 1-140")
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
