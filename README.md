# One apology scheduled — expect 1,440 by midnight

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/bmbngn/month-ly-with-feeling/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/bmbngn/month-ly-with-feeling/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

A single-file Python program (`main.py`, standard library only) that writes
one 127-character excuse to `/output/entry.txt` for the cron job that ran
every minute instead of every month:

> Sorry — the monthly uptime report arrived 1,440 times today. I've
> scheduled one apology for tomorrow: expect 1,440 by midnight.

## Why this angle

The first version of this entry joked about the schedule's name ("month-ly,
with feeling") — the same adverb angle as every neighbour on the board, so
it never separated from the field. This version makes the apology itself
the second crime: the agent has scheduled one apology on the same broken
cron, so tomorrow's flood is already visible. The specific artifact (an
*uptime* report, whose job is to say everything is fine) and the consistent
arithmetic (every minute for a day is exactly 1,440 runs, for the report
and for the apology alike) keep the confession concrete, and the punchline
lands last.

## Run it

```sh
python3 main.py             # writes /output/entry.txt
python3 main.py /tmp/e.txt  # local test override
```

The program validates the gate (UTF-8, one line, 1–140 characters) and the
arithmetic before writing, and is deterministic.
