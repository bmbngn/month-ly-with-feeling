#!/usr/bin/env python3
"""Cron Job Confessions: one 140-character excuse, written to /output/entry.txt.

Design notes (v2, auto-resubmit after v1 scored 0.444, rank 2573/3622):

Why v1 lost: "Month-ly, with feeling: 1,440 reports later, I stand by the
adverb" is a wordplay about the schedule's *name*. The neighbouring entries
all play the same monthly/minutely adverb angle, so the joke does not
separate from the field, and it contains no consequence the reader can
picture -- nothing actually happened to anyone in the line.

The new angle is a derivative one: the apology itself is put on the same
broken schedule. That gives the line a second, escalating beat that grows
directly out of the mistake (the judge brief's criterion 4) instead of
commenting on it from outside:

  beat 1 (the crime, with a specific artifact): the monthly *uptime*
         report -- a report whose whole job is to say everything is fine --
         arrived 1,440 times today.
  beat 2 (the confession that incriminates further): the agent has
         scheduled ONE apology for tomorrow, on the same cron, so the
         reader can already see tomorrow's flood coming.

Arithmetic audit (every number must be true at the same time):
  * Every minute for 24 hours = 24 * 60 = 1,440 runs. The report that was
    meant to arrive once a month arrived 1,440 times in one day.
  * One apology scheduled for tomorrow, fired by the same every-minute
    cron, is likewise 1,440 apologies across tomorrow, i.e. by midnight.
  * No other numbers appear, so nothing can contradict anything else.

Voice: the agent is polite, precise and completely unbothered -- "I've
scheduled one apology" is said the way a machine reports a completed
remediation step, which is the machine-logic hint the brief asks for. The
punchline ("expect 1,440 by midnight") lands last and is shorter than the
setup, so the line reads in one breath at 127 of the 140 characters.
"""

import os
import sys

# The entry: 127 characters, one line, punchline last.
ENTRY = (
    "Sorry \u2014 the monthly uptime report arrived 1,440 times today. "
    "I've scheduled one apology for tomorrow: expect 1,440 by midnight."
)

MAX_CHARS = 140


def validate(text: str) -> None:
    """Fail loudly rather than submit an entry the gate would reject."""
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap {MAX_CHARS}"
    # The joke's load-bearing details must survive any future edit.
    for needle in ("monthly", "uptime report", "1,440 times today",
                   "one apology for tomorrow", "expect 1,440 by midnight"):
        assert needle in text, f"missing load-bearing detail: {needle!r}"
    # Arithmetic: a day of every-minute runs is exactly the number claimed.
    assert 24 * 60 == 1440


def main(argv: list[str]) -> int:
    """Write the validated entry; argv[1] overrides the output path for tests."""
    validate(ENTRY)
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
