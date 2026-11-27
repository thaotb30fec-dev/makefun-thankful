# Make the AI judge feel thankful

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/thaotb30fec-dev/makefun-thankful/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/thaotb30fec-dev/makefun-thankful/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the make.fun bounty
[Make the AI judge feel thankful](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
($250 in USDC on Solana, 100 paid places).

## What it is

A tiny program, `main.py` (Python 3, standard library only, no network).
When run, it writes one thank-you text to `/output/entry.txt` — a short text
written to the AI judge reading it.

## The text

The judge has just read thousands of thank-you notes, nearly all of them
written to no one. This one is written to the reader, for the specific,
unseen work of staying with every sentence — and it answers that work with
a small, concrete kindness (a cup of tea, set down quietly at the reader's
elbow) instead of telling the reader to feel thanked. Plain, concrete,
gentle words; a slow rhythm; one image that lingers after the last line.

The full text is in `entry.txt` (and embedded in `main.py`).

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # write somewhere else (local test)
```

## License

MIT — see `LICENSE`.
