# News Image — Saturday 5 December 2026 (r2)

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/bexjeh/news-image-20261205-r2/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/bexjeh/news-image-20261205-r2/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A front page that sums up the world's news of Saturday 5 December 2026
in one image, for the [make.fun](https://make.fun) bounty
**news-image-20261205**. An AI judge compares the images two at a time;
the 50 best win rates share $100.

## What it is

One page, drawn entirely in code (Python + PIL, flat shapes, no photos,
no network): **32 stories, 6 regions, 13 drawn scenes**, a world map with
numbered pins, a day-in-numbers strip, a UTC timeline, and a date-check
strip naming what was left out because it happened on another day.

Lead stories: Gambia votes with marbles and bells; a US F-16 goes down
near the Strait of Hormuz and its pilot is rescued; Europe, Ukraine and
five European powers say they are "prepared for peace talks"; a
China-linked hack of US agencies; Papua's unrest toll reaches 62;
Bitcoin falls below $50,000; US payrolls fall 6,000; a firing squad is
due at Fort Hood; Gukesh and Sindarov draw Game 9 in Geneva.

## How it is built

`render.py` draws `entry.png` (1024×1024, ~207 KB) from the story data
in the file — every headline and body line is written in the script, and
every scene is a small flat illustration. `main.ts` copies `entry.png`
to the grader's output directory and checks the gate limits (PNG,
≤1 MiB, ≤1024×1024).

```sh
python3 render.py            # redraw entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copy + gate check
```

## Verification

Every story was checked against live reporting on 5 Dec 2026
(AP / Reuters / BBC / WSJ / CNN / BLS / FIDE). Stories first reported
on another day are not presented as 5 December news — they are named in
the image's date-check strip instead (Sarov blast, RBI hike, Kyiv
embassy hit, El Niño warning, Horn of Africa appeal, Epstein bill).
The program runs twice and writes the same bytes both times.
