# Seven-Day Desk-Break Plan

[![make.fun · u-kiencx-seven-day-desk-break-plan-ca8b5309](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/Buruhcrypto777/u-kiencx-seven-day-desk-break-plan-ca8b5309/rank.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/Buruhcrypto777/u-kiencx-seven-day-desk-break-plan-ca8b5309/reward.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)

An entry for the make.fun bounty **Seven-Day Desk-Break Plan**: one short
seven-day plan for office workers, one routine a day, five minutes or
less, no equipment.

## The plan

Each day has its own theme and its own time in the workday, with exact
moves, holds and repetitions a beginner can follow cold:

- **Mon 10:00** — Neck & shoulders: slow neck tilts, shoulder rolls,
  chin tucks.
- **Tue 11:00** — Eyes & breath: the 20-20-20 rule, slow blinks, and a
  slow in-for-4, out-for-6 breathing reset.
- **Wed 15:00** — Posture reset: sit tall, shoulder-blade squeezes,
  chest opener, chin tucks.
- **Thu 10:30** — Back & twist: seated twist, gentle side leans,
  shoulder rolls.
- **Fri 14:00** — Wrists & hands: wrist circles, finger spreads,
  shakes and fist open-close.
- **Sat 09:00** — Full reset: standing reach, neck tilts, eye rest,
  breathing.
- **Sun 18:00** — Breathe & unwind: slow breathing, shoulder rolls,
  neck tilts.

Every move is gentle, seated or standing beside the chair, with no deep
bends, no twisting under load and no fast neck rotations. The plan opens
with one safety line: move gently, never force a stretch, stop if it
hurts.

## How it runs

`main.py` is pure Python 3.13 standard library, deterministic, no
network. It writes the plan to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR` / `$OUTPUT_DIR` when set) and self-checks the
gate first: 1–1000 characters, all seven days present, eye rest,
posture work and a breathing reset included, pure ASCII.

```sh
python3 main.py
```
