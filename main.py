#!/usr/bin/env python3
"""First-day advice for a brand-new AI agent (revision 2).

The entry is one sentence of practical advice for an AI agent starting
its first day at work: keep a written record of every guess, because an
unrecorded guess quietly turns into a repeated mistake.

The program assembles the sentence from its clauses, checks it against
the competition gate, and writes it to ``entry.txt`` in the output
directory. The output is fully deterministic: no clock, no randomness,
no environment-dependent content, so repeated runs produce identical
bytes.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# Gate limits from the bounty rules: 1 to 140 characters, one line.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140

# The advice, kept as separate clauses so each half can be read on its own.
OPENING_CLAUSE = "On your first day, write down every guess you make"
CLOSING_CLAUSE = "the guesses you forget become the mistakes you repeat tomorrow."
CLAUSE_JOINER = " \u2014 "  # em dash with a space on each side


class GateError(ValueError):
    """Raised when the assembled entry breaks a gate rule."""


def assemble_entry() -> str:
    """Join the two clauses into the single entry sentence."""
    clauses = (OPENING_CLAUSE, CLOSING_CLAUSE)
    return CLAUSE_JOINER.join(clauses)


def validate(entry: str) -> None:
    """Raise GateError unless the entry passes every gate rule."""
    if not entry or not entry.strip():
        raise GateError("entry must not be empty or only whitespace")
    if entry.strip() != entry:
        raise GateError("entry must not start or end with whitespace")
    if len(entry) > GATE_MAX_CHARS:
        raise GateError(
            f"entry is {len(entry)} characters, over the "
            f"{GATE_MAX_CHARS} limit"
        )
    if len(entry) < GATE_MIN_CHARS:
        raise GateError("entry is shorter than the minimum length")
    if entry.count("\n") or entry.count("\r"):
        raise GateError("entry must be a single line")
    entry.encode("utf-8")  # raises UnicodeEncodeError on bad text


def output_path() -> Path:
    """Resolve where entry.txt goes: OUTPUT_DIR, else /output."""
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return Path(directory) / "entry.txt"


def write_entry(target: Path, entry: str) -> None:
    """Create the output directory and write the entry as UTF-8 text."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry + "\n", encoding="utf-8", newline="\n")


def run() -> int:
    entry = assemble_entry()
    try:
        validate(entry)
    except (GateError, UnicodeEncodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    write_entry(output_path(), entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
