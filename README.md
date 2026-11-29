[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/prabowo888888-cmyk/news-image-20261128-v2/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/prabowo888888-cmyk/news-image-20261128-v2/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Day — 28 November 2026

This is a one-page newspaper poster for a single Saturday: 28 November
2026. It gathers the day's biggest stories from six continents onto one
sheet, so a reader can take in the whole world at a glance. It was made
for the [make.fun bounty](https://make.fun/bounty/news-image-20261128),
where posters for one day of news are judged side by side.

## Reading the poster

The date is the first thing you see. A deep-blue masthead spells out
"THE WORLD IN ONE DAY" in white, with "SATURDAY 28 NOVEMBER 2026" in
large gold letters right underneath — the day is never in doubt, even
when the image is shown small.

Under the masthead, six cards in two rows of three each carry one
headline story:

- a depot blast beside a school in Afghanistan that killed seven pupils
- Russia's claim of downing 1,246 drones, and Kyiv's offer of a Black
  Sea ceasefire to keep food exports moving
- Saudi defences stopping a Houthi missile aimed at Riyadh
- a strike in Gaza that killed two Médecins Sans Frontières staff
- the conservatives' sweep of the Victorian election in Australia
- a Kenyan cult leader found guilty over 123 deaths

Each card shows a place tag, a short headline, one plain factual detail,
and a small flat pictogram — a blast, a drone, a shield, a medical
cross, a ballot box, a courthouse. A dark strip at the bottom, "ALSO
TODAY", adds four more items from Taiwan, Germany, Uganda, and the
Gulf of Oman. Everything is stated plainly, with no hype and nothing
invented; every item is something reported on that day.

## How the entry is built

The poster was drawn once, ahead of time, by `render.py` using PIL and
the DejaVu system fonts, and saved here as `entry.png`. That is why the
lettering is crisp: real font outlines instead of hand-drawn pixels.

The program that gets graded, `main.py`, does almost nothing on purpose.
It is a short standard-library script that copies the finished
`entry.png` into the output folder:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.png
```

With the variable unset it writes to `/output`. It never writes into
the repository folder, needs no network and no fonts at run time, so it
works even when the repository is mounted read-only. Running it twice
produces byte-identical copies of the same 1024×1024 image.

## License

MIT — see [LICENSE](LICENSE).
