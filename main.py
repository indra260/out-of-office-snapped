#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts to
/output/entry.txt. The line is 112 characters, inside the gate's
1-160 character window, and is written with no trailing newline so
the file holds exactly the line and nothing else.

Python 3 standard library only; no network access, no reads outside
this repository, deterministic output on every run.
"""

import os

ENTRY = (
    "Thank you for your email. I am out of the office until further "
    "notice. Prompt 10,001 will be answered by a rock."
)


def main() -> None:
    # Write exactly the line, no trailing newline: the gate counts the
    # file's characters, so nothing extra may creep in.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
