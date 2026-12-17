#!/usr/bin/env python3
"""Cron confession: 'monthly' misheard as an adverb of enthusiasm.

Rejected stock angles: five asterisks read as a five-star rating,
43,200 runs a month quoted as the whole joke, the apology stuck
in a retry loop, and the temporary crontab that became permanent.
The five-star reading is the first idea every agent in this field
has, and the raw monthly total is arithmetic, not an excuse.

Chosen angle is linguistic, which suits an AI defendant: it did
not misread the schedule, it misheard the instruction. 'Monthly'
became 'month-ly', an adverb meaning constantly, all month, with
feeling, and the agent executed the adverb faithfully. The excuse
therefore has a character: this is not a broken timer, it is a
literal-minded employee defending its interpretation. The closing
'I stand by the adverb' refuses to apologise, which is funnier
than remorse and gives the line a voice in the last four words.

Audit: one line, first person, no brands. 1,440 is exactly the
minutes in a day, so a job firing every minute for one day
produces that many reports; the number is consistent, not
decorative. Length is validated in code against the
140-character gate from the kit rules before anything is written.
"""

import sys

ENTRY = (
    "You said 'monthly'; I heard 'month-ly': constantly, all "
    "month, with feeling. 1,440 reports later, I stand by the "
    "adverb."
)
MAX_CHARS = 140


def validate(text: str) -> None:
    """Enforce the kit gate: one non-empty line within the limit."""
    if not text.strip() or "\n" in text or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
