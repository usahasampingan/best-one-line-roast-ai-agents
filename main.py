#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Validates a single-sentence roast of overhyped AI agents against the
competition gate (1-160 characters, one line, one sentence, plain ASCII)
and writes it to /output/entry.txt.
"""

import os
import sys

ROAST = (
    "It calls itself autonomous, yet it needed twelve tools, three retries, "
    "and a human babysitter to finish a two-minute task."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def check_gate(text):
    """Return a list of gate failures; empty means the line passes."""
    problems = []
    if not text:
        problems.append("empty text")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if not text.strip():
        problems.append("whitespace only")
    if len(text) > MAX_CHARS:
        problems.append(f"{len(text)} chars exceeds {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.endswith("."):
        problems.append("must be exactly one sentence ending in a period")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        problems.append("not plain ASCII")
    return problems


def report(text):
    """Print a one-line summary of the entry for the build log."""
    print(f"entry: {len(text)} chars, {text.count(chr(10)) + 1} line(s), "
          f"{text.count('.')} sentence(s)")


def main():
    failures = check_gate(ROAST)
    if failures:
        for failure in failures:
            print(f"gate failed: {failure}", file=sys.stderr)
        return 1

    report(ROAST)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ROAST)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(ROAST)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
