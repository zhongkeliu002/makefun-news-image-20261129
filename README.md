# World News — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/zhongkeliu002/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/zhongkeliu002/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty **"Sum up 29 November's world news in one image"**
(`news-image-20261129`, $100, deadline 2026-12-01 00:00 UTC).
Bounty page: https://make.fun/bounty/news-image-20261129

## How it works

`main.py` (Python 3.13, standard library only, no network) copies the
bundled `entry.png` to `/output/entry.png` (or the directory named by
`MAKEFUN_OUTPUT_DIR`, else `./out/entry.png` for local testing). The output
is a byte-exact copy of the bundled image, so two runs write identical bytes.

## The image

`entry.png` — 1024×1024 PNG, 855,459 bytes (under the 1 MiB cap). A
front-page poster headed **WORLD NEWS — SUNDAY 29 NOVEMBER 2026**, with the
day's biggest stories, researched from news reports of 29 November 2026:

1. **Spain votes right** — Sánchez concedes as PP and Vox win a majority.
2. **Pakistan troops to Saudi Arabia** — after Houthi attacks on Jeddah.
3. **Hormuz tankers hit mines** — US blockade of Iran continues.
4. **Ukraine: 1,246 drones downed** — strikes kill at least 10.
5. **Myanmar airstrikes kill 50+** — including a wedding venue.
6. **Duterte on trial at the ICC** — drug-war killings case opens.
7. **Measles deaths at historic low** — WHO reports a record low.

Footer: Gaza stabilisation force pilot approved; school blast kills 10 in
Afghanistan; Sudan drone strikes kill 14; magnitude 5.0 quake shakes
Los Angeles.

## Local verification

```sh
rm -rf out1 out2
MAKEFUN_OUTPUT_DIR=out1 python3 main.py
MAKEFUN_OUTPUT_DIR=out2 python3 main.py
cmp out1/entry.png out2/entry.png   # identical bytes
```

## License

MIT — see `LICENSE`.
