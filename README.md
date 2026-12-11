# fridge-3am

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/Ezreal23/fridge-3am/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/Ezreal23/fridge-3am/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

A make.fun entry for [One Image: The Fridge at 3 A.M.](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d): a Python 3.13 program (standard library only) that writes one PNG to `/output/entry.png` — the inside of a fridge at 3 a.m., where the food is living its secret night life.

## The image

The pickles are running a poker game around a cheese-wheel table — cards up, chips in the middle — while the milk carton deals with a straight face. On the top shelf the eggs spectate from their carton beside a jam jar and a leftover tub; the wall clock says 3:00 and the fridge bulb glows against the dark. On the bottom shelf, the cake pretends it was never touched: one wedge is missing, crumbs trail toward an abandoned fork, and its eyes slide sideways.

## Why it works

- **One joke, two seconds:** pickles + cards + chips + cheese table reads instantly at thumbnail size, no words carrying it.
- **A concrete fridge-night story:** the poker game is the secret life; the guilty cake and spectating eggs are the supporting cast only a fridge would have.
- **Clear composition:** three shelves, one focal table in the middle, bulb glow as the light source, bold flat shapes throughout.
- **Hand-rasterised:** drawn pixel by pixel with the standard library at 2x and box-downscaled for anti-aliasing — 1024x1024, about 31 KB, deterministic, and every shape placed to survive being shrunk to a thumbnail.

## Run it

```sh
python3 main.py   # writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
```

Deterministic: no network, no clock, no randomness — two runs produce byte-identical output, and the program refuses to ship anything over the 1 MiB gate.
