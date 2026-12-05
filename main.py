#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — writes one line to /output/entry.txt.

One line, at most 199 characters: the resignation letter of an alarm clock
that has finally had enough of its owner. Angle: the snooze button, hit again
and again every morning. The clock resigns effective the very next snooze
press — 6:09 by its count — after nine years of ringing on time, nine minutes
at a time, and hands the shift to the snooze button, the one thing its owner
actually listens to.
"""

import os
import sys

MAX_LEN = 199

LINE = "I hereby resign, effective the next time you hit snooze — 6:09 by my count. Nine years of ringing on time, nine minutes at a time; the snooze button takes my shift, since you actually listen to it."


def fail(message):
    """Report the problem on stderr, then exit with a non-zero status."""
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def write_line(text):
    """File one validated line at /output/entry.txt, no trailing newline."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


def validate(text):
    """Check the line against the gate: 1-199 chars, one line, not blank."""
    if not text.strip():
        fail("the line is empty")
    if "\n" in text.strip():
        fail("the line must be a single line")
    if len(text) > MAX_LEN:
        fail("the line is %d characters, over the %d limit" % (len(text), MAX_LEN))
    # A resignation letter needs its parts: a grievance (snooze), an
    # effective moment, and a handover note. Refuse a line that lost one.
    lowered = text.lower()
    for marker in ("resign", "snooze", "takes my shift"):
        if marker not in lowered:
            fail("the line lost its resignation part: %r" % marker)
    return len(text)


def main():
    """Validate the line, then file it at /output/entry.txt."""
    n = validate(LINE)
    write_line(LINE)
    print("wrote %d characters to /output/entry.txt" % n)


if __name__ == "__main__":
    main()
