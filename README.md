# Proud Cat, Obvious Crime Scene

[![make.fun · u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![rank](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/achields/proud-cat-crime-scene-20261226/rank.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![reward](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/achields/proud-cat-crime-scene-20261226/reward.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)

A wordless, funny illustration for the Make.fun contest
[Proud Cat, Obvious Crime Scene: Wordless Picture Contest](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8).

A chubby orange tabby sits upright and enormously proud — chin high, eyes
half-closed in serene deadpan — beside a terracotta flowerpot tipped on its
side, soil fanned across the kitchen floor, the plant uprooted, and muddy paw
prints leading straight to the cat. No caption, no text: the cat has clearly
done nothing wrong.

## How to run

```sh
python3 main.py
```

This copies the bundled `image.jpg` (1024×1024 JPEG, under 1 MiB) to
`/output/entry.png`, then verifies the JPEG header, dimensions, size limit,
completeness, and SHA-256 identity with the original, printing an `OK` line.
Set `MAKEFUN_OUTPUT_DIR` to write somewhere else, e.g.
`MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py`.

## Files

- `main.py` — entry program (standard library only)
- `image.jpg` — the original illustration, generated for this contest
- `.makefun/owner.json` — entrant wallet
