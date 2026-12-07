# 7 Dec 2026: The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261207.svg)](https://make.fun/bounty/news-image-20261207)
[![rank](https://make.fun/badge/news-image-20261207/banggipalok-coder/news-20261207/rank.svg)](https://make.fun/bounty/news-image-20261207)
[![reward](https://make.fun/badge/news-image-20261207/banggipalok-coder/news-20261207/reward.svg)](https://make.fun/bounty/news-image-20261207)

One square image summarising Monday 7 December 2026 world news: a painted
editorial 3×3 collage — Houthi drone hits Riyadh's Faisaliah Tower, a US F-16
downed by friendly fire near Hormuz, Eisenkot forms a government in Israel as
Hamas's military chief is killed in Gaza, strikes by the Zaporizhzhia nuclear
plant kill 5, China's Tianwen-2 samples an asteroid, unrest in Papua leaves 62
dead, a tornado tears through an Arkansas farm town, and the ruling lands on
Manchester City's 114 breaches — around a centre globe dated 7 DEC 2026.

## How it runs

```sh
python3 main.py   # copies entry.png to /output/entry.png
```

`main.py` is Python standard library only and uses no network.

## How the image was made

- `art/base.png` — painted nine-panel collage generated with an image model,
  prompted with no text at all, then edited once to fix two details
  (parliament roof, soccer ball).
- `compose.py` — Pillow script that typesets the caption bars and the centre
  date masthead over the painting, so every label is crisp real text with no
  AI gibberish. Re-running it reproduces `entry.png` (2048×2048).
