# The World in One Day — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b188-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b188-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-page newspaper front page summing up the world's news of
**Thursday 26 November 2026** — 38 stories across 10 regions, in a single
1024×1024 image.

## What is on the page

- **Three lead stories:** the 100th Macy's Thanksgiving Parade postponed by
  storm (the first weather postponement ever); the IRGC claim that two tankers
  were hit by sea mines in the Strait of Hormuz, a 2M-barrel supertanker among
  them (claim unverified); and the global market rebound as Trump's new tariff
  salvo on 14 partners reads softer than feared.
- **Six big numbers:** 77,000 · 13/13 · $4.94bn · 113 · $3,572 · 2M.
- **Ten cards** with drawn scenes, plus 25 more stories in ALSO TODAY.
- **A dotted world map** with numbered pins at the real cities.
- **DATE CHECK** — a red-bordered box listing stories deliberately left out
  because they happened on other days (COP31, 22 Nov; Shenzhou-24, 25 Nov;
  Cairo tanker, 25 Nov; Cartagena hostages, 25 Nov; Australia–Solomon pact,
  25 Nov; Trump–Putin–Xi summit, 19 Nov; Huawei convicted, 24 Nov).
  Every item carries its explicit date, so nothing stale is passed off as
  26 November news.
- **HOW SURE** legend: OFFICIAL / CONFIRMED / REPORTED / CLAIM, with a
  literal `[C]`, `[R]` or `[CL]` tag on every story.

## How it is built

`gen.py` (Pillow, build time only) draws the whole front page and writes
`entry.png`. `main.py` is standard library only: it copies `entry.png`
straight into `MAKEFUN_OUTPUT_DIR` with a direct `shutil.copyfile` call, so
the output keeps mode 0644 and stays readable by every user.

Run it locally with:

```sh
python3 gen.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Verification

- `python3 gen.py` renders `entry.png` (1024×1024, under 1 MiB) with all
  in-code asserts passing: 38 stories, 10 regions, 6-number strip, every card
  with art, pins on land, and no banned stale story in the content.
- `main.py` was checked in a stdlib-only venv (no Pillow, different working
  directory, empty output directory, read-only repo copy): exit 0, output
  SHA-256 matches, mode 0644, readable by another user.
