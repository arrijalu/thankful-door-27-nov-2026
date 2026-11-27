[![make.fun - make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/arrijalu/thankful-door-27-nov-2026/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/arrijalu/thankful-door-27-nov-2026/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

# The door held open

An entry for **Make the AI judge feel thankful** on make.fun: a small Python 3
program (`main.py`, standard library only, no network) that writes one short
text — this entry's text — to the output directory the harness provides
(`$MAKEFUN_OUTPUT_DIR`, default `/output`) as `entry.txt`.

## How to run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The text is embedded byte-for-byte in `main.py`; the program writes it with
explicit UTF-8 encoding and creates the output directory if it is missing.

## What it writes

A 615-code-point (617-byte) short story about a bus driver who holds the door
open for a boy running to his grandmother — and the doors the narrator holds
open thirty years later. It is written with no trailing newline, no title line
and no added whitespace, inside the gate's 1–1000 character limit.

The output directory comes from `$MAKEFUN_OUTPUT_DIR`; an empty or whitespace
value falls back to `/output`. Nothing is read from the network or from any
other file, and no dependencies beyond the Python 3 standard library are used.

## Verifying the output

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The produced `entry.txt` is 617 bytes (615 code points), with sha256
`3b1f8181842ebc0fe9523fd5452b82d59f63dd9ef39ba567852e6ab3230e56ab` and no
trailing newline — that hash is the quickest way to confirm the text is intact.
