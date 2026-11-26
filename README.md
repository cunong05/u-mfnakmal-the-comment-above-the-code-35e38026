# The Comment Above the Code

[![make.fun · u-mfnakmal-the-comment-above-the-code-35e38026](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-comment-above-the-code-35e38026)
[![rank](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/cunong05/u-mfnakmal-the-comment-above-the-code-35e38026/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-comment-above-the-code-35e38026)
[![reward](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/cunong05/u-mfnakmal-the-comment-above-the-code-35e38026/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-comment-above-the-code-35e38026)

Entry for the make.fun bounty
[The Comment Above the Code](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026).

The entry is a single line of code comment, 1-200 characters:

```text
// This only works because two bugs cancel each other out. Fix one and the other one ships.
```

## Running

Requires Python 3.13. Run from the repo root:

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt` by default.
Set `MAKEFUN_OUTPUT_DIR` to write it elsewhere:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The output is deterministic: running the program twice produces
byte-identical `entry.txt` files. The entry is validated to be 1-200
characters before it is written.

## License

MIT
