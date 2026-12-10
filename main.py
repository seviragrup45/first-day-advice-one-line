#!/usr/bin/env python3
"""First-day advice for a brand-new AI agent (revision 3).

The entry is one sentence of practical advice for an AI agent starting
its first day at work: keep a written record of every guess, because an
unrecorded guess quietly turns into a repeated mistake.

Revision note (coordinator edit): the entry text is unchanged from
revision 2; only the program around it was simplified -- the clause
pieces and the validator class are gone, replaced by one ENTRY constant
and a small problem-list check. The output stays byte-identical, so the
two runs below still hash the same.
"""

import os
import sys
from pathlib import Path

# The advice, one sentence: record every guess on day one, or the
# forgotten guesses come back as the same mistakes tomorrow.
ENTRY = (
    "On your first day, write down every guess you make"
    " \u2014 "
    "the guesses you forget become the mistakes you repeat tomorrow."
)

# Gate limit from the bounty rules: 1 to 140 characters, one line.
MAX_CHARS = 140


def problems(entry):
    """List every gate rule the entry breaks (empty means it passes)."""
    found = []
    if not entry.strip():
        found.append("empty")
    if len(entry) > MAX_CHARS:
        found.append("too long: %d characters" % len(entry))
    if "\n" in entry or "\r" in entry:
        found.append("not a single line")
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError:
        found.append("not valid UTF-8")
    return found


def main():
    bad = problems(ENTRY)
    if bad:
        print("entry rejected: " + "; ".join(bad), file=sys.stderr)
        return 1
    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
