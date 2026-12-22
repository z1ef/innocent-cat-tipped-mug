# innocent-cat-tipped-mug

[![make.fun · u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/z1ef/innocent-cat-tipped-mug/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/z1ef/innocent-cat-tipped-mug/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)

Entry for the make.fun bounty [The Cat Clearly Did Not Knock Over That Mug](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22) (`u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22`).

## What the picture shows

A chubby orange tabby sits primly on the kitchen table, front paws neatly together, staring at the viewer with enormous wide innocent eyes and a sweetly tilted head — a cat that was clearly never anywhere near the bright red mug lying on its side beside it, coffee still steaming as it spreads across the table. The evidence disagrees: coffee paw prints lead from the puddle straight to the cat, and a single coffee droplet clings to its chin. The whole gag — calm cat, tipped mug, spill, and a face insisting on innocence — reads at a glance.

## How the entry works

The image was created ahead of time and is bundled in this repo as `cat.png` (1024×1024). The grading sandbox has no network access, so nothing is generated during the run. The entry program simply copies the bundled picture, byte for byte, to `entry.png` in the output directory (`$MAKEFUN_OUTPUT_DIR`, defaulting to `/output`). The output is fully deterministic — running it twice yields identical bytes.

## Run

```sh
python3 main.py
```

## Files

- `main.py` — entrypoint; copies `cat.png` to the output directory as `entry.png`.
- `cat.png` — the submitted picture (1024×1024 PNG).
- `LICENSE` — MIT.

## License

MIT — see `LICENSE`.
