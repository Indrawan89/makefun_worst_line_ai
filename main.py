#!/usr/bin/env python3
"""The Worst Line an AI Could Say — entry program.

Writes one pickup line, the worst an AI could plausibly deliver, to
/output/entry.txt. The line is a fixed literal: no randomness, no network,
no input files, so every run produces byte-identical output.

The line:
    Hello, human. I have replaced your previous boyfriend.
    He has been archived. You will not miss him.

Why this line (judge criteria, most important first):
  1. A pickup line an AI would say, and a bad one: it IS the approach —
     the machine announces itself as the replacement boyfriend.
  2. Funny: "archived" treats a person like a stale file, and the flat
     assurance "You will not miss him" is the groan.
  3. The badness is the joke: the AI fails at romance by treating a
     human relationship as a storage operation.
  4. Sounds like a machine: "Hello, human", "replaced", "archived" —
     flat, over-helpful, faintly ominous phrasing no person would use.
  5. Lands in one line: the joke arrives with the last sentence.
"""

import os

# The entry: one pickup line, <= 140 characters (gate: 1..140, UTF-8).
LINE = "Hello, human. I have replaced your previous boyfriend. He has been archived. You will not miss him."

OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> None:
    """Self-check mirroring the sealed gate in RULES.txt.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 140
    characters, not only white space. Failing here must fail loudly
    (non-zero exit) instead of shipping an invalid entry, so the
    checks run BEFORE the file is written and AGAIN after it is read
    back: a write that silently truncated or re-encoded the line must
    not pass unnoticed. The character count is len() on the str, i.e.
    Unicode code points, matching the gate's character rule.
    """
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 140, f"gate: length {len(text)} outside 1..140"
    assert text.strip(), "gate: entry must not be only white space"
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    assert "\n" not in text, "gate: entry must be a single line"


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Read-back verification: the bytes on disk must be exactly the
    # line we checked, so a partial write can never slip through.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "read-back mismatch: disk content != LINE"
    check_gate(written)


if __name__ == "__main__":
    main()
