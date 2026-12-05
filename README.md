# The World in One Day — Saturday, 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/sw897636-web/news-image-20261205/rank.svg)](https://make.fun/c/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/sw897636-web/news-image-20261205/reward.svg)](https://make.fun/c/news-image-20261205)

A make.fun entry for the **news-image-20261205** bounty: one image that sums
up the world's news of **Saturday 5 December 2026** — 13 dated stories from
six continents, a numbers strip, a world map with numbered pins, an ALSO ON
table, and a DATE CHECK footer listing the near-miss news that was excluded
because it happened on another day.

## The image

`entry.png` (1024×1024, PNG) is rendered by `render.py` (Pillow, DejaVu
Condensed fonts) and copied to the output directory by `main.ts`.

Stories on the day, all verified against Reuters, AP, BBC, WION, the
Jerusalem Post, Al Jazeera, CNA and the Horizon daily digest:

1. Tunnel fire kills 26 in Fujian, China
2. 30 hostages seized at the Reko Diq mine, Pakistan
3. Houthi missile hits Farasan Port pier, Saudi Arabia
4. Trump names Mike Waltz press secretary
5. Iran says the US F-16 was downed by friendly fire
6. Coalition downs a Houthi missile aimed at Riyadh
7. Crypto wipe: $400B gone in two days
8. Rome opens a 2nd-century cistern to the public
9. Eisenkot vows an emergency government in Israel
10. Bitcoin steadies near $45,194
11. Skype co-founder warns of AI "extinction"
12. Nauru orders HIV tests for travellers from Fiji
13. Syria and Israel trade accusations at the UN

Two events scheduled for Saturday night — the Abu Dhabi Grand Prix
qualifying and the Fort Hood firing-squad execution — had no outcome yet
when this image was made. They are listed as scheduled events under
ALSO ON and in the "STILL TO COME TONIGHT" box, not presented as results.

## Run

```sh
python3 render.py          # re-render entry.png (1024x1024)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copy it to out/entry.png
```

`main.ts` does one thing: it copies `entry.png` to the output directory.
It needs no network and writes the same bytes on every run.

## License

MIT — see `LICENSE`.
