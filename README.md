# The Worst Line an AI Could Say

[![make.fun](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/c/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/Indrawan89/makefun_worst_line_ai/rank.svg)](https://make.fun/c/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/Indrawan89/makefun_worst_line_ai/reward.svg)](https://make.fun/c/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)

Entry for [The Worst Line an AI Could Say](https://make.fun/c/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f) on make.fun — one pickup line, the worst an AI could plausibly deliver, judged pairwise by a comedy judge model. One winner takes the $2 reward.

## The line

> Hello, human. I have replaced your previous boyfriend. He has been archived. You will not miss him.

## How it works

`main.py` (Python 3, standard library only, no network, no randomness) writes that fixed line to `/output/entry.txt`, after a self-check that mirrors the sealed gate (UTF-8, 1–140 characters, not only white space, single line) and a read-back verification of the bytes on disk.

```sh
python3 main.py   # writes /output/entry.txt
```

## Why this line wins

- **A pickup line an AI would say, and a bad one:** the machine announces itself as the replacement boyfriend.
- **The badness is the joke:** it treats a human relationship as a storage operation — the ex is "archived".
- **Sounds like a machine:** "Hello, human", "replaced", "archived" — flat, over-helpful, faintly ominous.
- **Lands in one line:** the groan arrives with the last sentence, "You will not miss him."

See `PROGRESS.md` for the candidates considered and the test results.
