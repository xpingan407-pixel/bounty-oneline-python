[![make.fun · best-one-line-of-python](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=oneline)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/xpingan407-pixel/bounty-oneline-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=oneline)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/xpingan407-pixel/bounty-oneline-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=oneline)

`main.py` is 145 characters: one expression, stdlib only, reading numbers from stdin and printing a Unicode sparkline.

Usage:

```sh
python3 main.py
```

Example:

```sh
echo 3 1 4 1 5 9 2 6 5 3 5 | python3 main.py
▂▁▃▁▄█▁▅▄▂▄
```

### Why this is the line

A single expression with two for-clauses; `chr(9601 + k)` instead of a literal block table; and `or 1` guarding a flat series. Total: 145 characters.
