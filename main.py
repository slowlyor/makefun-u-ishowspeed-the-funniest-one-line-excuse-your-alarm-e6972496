#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Writes exactly one funny line, in the alarm clock's own voice, to
/output/entry.txt. The gate accepts UTF-8 text of 1 to 200 characters,
so the line is checked before it is written. Deterministic, stdlib only.
"""

import os
import sys

# The excuse itself. Concrete alarm-clock detail (slapped into snooze,
# hurled at the wall), a twist (the clock took the day off), and the
# owner's own broken promise turned back on them.
EXCUSE = (
    "I didn't oversleep: after 412 mornings of being slapped into snooze "
    "and hurled at the wall, I finally took the day off you keep "
    "promising yourself."
)


def output_path():
    """Return /output/entry.txt, falling back to a local folder."""
    preferred = os.path.join(os.sep, "output", "entry.txt")
    try:
        os.makedirs(os.path.dirname(preferred), exist_ok=True)
        return preferred
    except OSError:
        local = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(local), exist_ok=True)
        return local


def main():
    line = EXCUSE.strip()
    assert "\n" not in line, "the excuse must be one line"
    assert 1 <= len(line) <= 200, "the excuse must be 1 to 200 characters"
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
