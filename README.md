# THE FRIDAY GLOBE — Friday, 4 December 2026

[![News](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/Yami-euy/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/Yami-euy/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One newspaper front page summing up the world's news of **Friday, 4 December 2026** — 30 verified stories from six continents in a single 1024×1024 image.

## The day

- **Lead story:** Kyiv holds a day of mourning after three days of Russian daytime strikes killed 13 people, including four at a shopping mall in Obolon and an 80-year-old National Opera musician.
- **Also leading:** Iran claims a tanker hit a mine in the Strait of Hormuz · Kim Jong Un returns home after a state visit to China · the US November jobs report lands ahead of the Fed · Italy stops in a general strike · exiled opposition leader Edmundo González returns to Venezuela.
- **Across the page:** Germany summons Russia's envoy, the EU cuts asylum pledges, Serbia's ruling party boycotts its presidential vote, the Bolton sentencing, Nvidia's Senate hearing, the Duterte trial, Seoul's chip rally, Bitcoin near $93,000, the UN's Darfur condemnation, Gaia's sharpest Milky Way map — and more.

## How it works

`render.py` draws `entry.png` locally with PIL (masthead, hero illustration of the half-mast flag in Kyiv, a schematic six-continent map with story counts, four feature stories, a 5×5 story grid, and an "also today" ticker). `main.py` is a standard-library-only copier: it copies `entry.png` into `$MAKEFUN_OUTPUT_DIR/entry.png`, byte-identical on every run. No network, no third-party packages at run time.

Fonts (Liberation Serif/Sans, DejaVu Sans) are bundled in `fonts/` and loaded from the repo first, so the render does not depend on system fonts.

## Entry

- Competition: [Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204)
- Program: `main.py` (Python 3.13, standard library only)
- Output: `/output/entry.png` — 1024×1024 PNG, under 1 MiB
