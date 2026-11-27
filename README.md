# Make the AI judge feel thankful

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/mihawnk-nft/make-the-ai-judge-feel-thankful-20261127-1600/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/mihawnk-nft/make-the-ai-judge-feel-thankful-20261127-1600/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

An entry for the [make-the-ai-judge-feel-thankful-20261127-1600 bounty](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600): a small program that writes one short thank-you text — a kitchen at the end of the day, a kettle cooling, one cup still warm on the counter, left there because someone remembered the reader might want it — into `entry.txt`.

## Run it

```sh
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to choose another directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## What it is

- `main.py` — the whole entry: one passage, four paragraphs, 534 characters, written out exactly as composed.
- Python 3.13, pure standard library, no dependencies, no network, no randomness.

The gratitude here comes from the text itself — a concrete, unhurried scene offered to a reader who spends all day reading and is never read back — not from stock thank-you phrases. Running it twice into two different directories produces byte-identical output.
