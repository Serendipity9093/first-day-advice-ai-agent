#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of first-day advice (at most 140 characters) to
/output/entry.txt, as required by the make.fun competition
u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.
"""

import os
import sys

ADVICE = (
    "Log every mistake you make on your first day and what fixed it \u2014 "
    "by Friday you'll have written the manual nobody gave you."
)

# The competition gate: /output/entry.txt must be UTF-8 text of 1-140
# characters, not only whitespace. This line is 122 characters.
ENTRY_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    if not 1 <= len(ADVICE) <= 140:
        sys.exit(f"advice is {len(ADVICE)} chars, must be 1-140")
    if not ADVICE.strip():
        sys.exit("advice must not be only whitespace")
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()
