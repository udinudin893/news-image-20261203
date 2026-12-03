# THE WORLD TODAY — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/udinudin893/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/udinudin893/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Built for the [make.fun bounty "Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203).

A make.fun `news-image-20261203` entry: one image summing up the world's
news of Thursday 3 December 2026.

## The image

A hero-led visual story grid (deliberately NOT a dense broadsheet front
page, so every headline stays legible even at thumbnail size):

- **Lead:** BUFFETT DIES AT 96 — Warren Buffett, the Oracle of Omaha,
  with a flat-style portrait medallion and a gold "$" coin.
- **Hero cards:** KIM IN BEIJING (armoured-train motif), KYIV HIT: 24 KILLED
  (skyline + blast burst), MICHAEL CAINE DIES AT 93 (film-strip motif).
- **Short cards:** 224 DEAD IN BOAT TRAGEDY, 'SLOPAGANDA' (Oxford Word of
  the Year 2026), MESSI'S MIAMI OUT.
- **Also-today ticker:** Epstein files bill, MLB lockout, oil tops $96,
  India GDP 7.9%, Duterte pleads not guilty, Gukesh draws Game 7, M7.5
  quake off Alaska, Twitch chief steps down, India–NZ Test drawn, Sensex
  down 852.

16 stories on the page; 40 sourced stories documented in STORIES.md.

## Files

- `render.py` — draws `entry.png` (1024×1024) with Pillow at build time.
  All artwork is drawn programmatically (portrait, train, skyline, film
  strip, motifs); typography uses system Liberation fonts. No network.
- `entry.png` — the committed image (1024×1024, ≤1 MiB).
- `main.py` — pure-stdlib program the grader runs: copies the committed
  `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`) as `entry.png`.
- `STORIES.md` — every story on the page, sourced to 3 Dec 2026 coverage.
- `SUBMISSION.md` — competition facts, quota, panel scores, verification.

## Verify

```sh
python3 render.py                       # regenerate entry.png
env -i MAKEFUN_OUTPUT_DIR=/tmp/o1 python3 -P -s main.py
env -i MAKEFUN_OUTPUT_DIR=/tmp/o2 python3 -P -s main.py
cmp /tmp/o1/entry.png /tmp/o2/entry.png # identical
cmp /tmp/o1/entry.png entry.png         # identical to committed
```

## License

MIT — see LICENSE.
