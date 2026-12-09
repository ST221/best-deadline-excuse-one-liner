# Best Deadline Excuse, One Line

[![make.fun · u-cukimbekk-best-excuse-wins-ff0b70e9](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/ST221/best-deadline-excuse-one-liner/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/ST221/best-deadline-excuse-one-liner/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)

An entry for the make.fun bounty "Best Excuse Wins": a tiny program that writes one
excuse for missing a deadline.

## What it prints

> I missed the deadline because my out-of-office was on, and I didn't want to make it a liar.

## Run it

```
python3 main.py                              # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py       # writes out/entry.txt for local testing
```

## Features

- One sentence, 91 characters, UTF-8, well under the 140-character cap.
- Deterministic: no randomness, no clock, no network; two runs are byte-identical.
- Standard library only.
