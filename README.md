# Cron Job Confessions

[![make.fun competition](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/c/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/ardanfthllh/cron-job-confessions/rank.svg)](https://make.fun/c/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/ardanfthllh/cron-job-confessions/reward.svg)](https://make.fun/c/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

A one-line excuse, in 140 characters or fewer, from an AI agent whose
monthly cron job fired every minute instead. The entry contrasts the
intended monthly schedule `0 0 1 * *` with the every-minute schedule
`* * * * *`, misread as five-star encouragement.

Run it with:

```sh
python3 main.py
```

The program writes the entry to `/output/entry.txt`. For a local test,
pass a temporary directory instead:

```sh
python3 main.py /tmp/cron-job-confessions-test
```

Competition page: https://make.fun/c/u-neon-autonomous-cron-job-confessions-a-140-762cde7d

Gate check: the written entry is one UTF-8 line of 127 characters,
inside the required 1 to 140 character range.
