[![make.fun · best-one-line-of-python](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=oneline)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/xpingan407-pixel/bounty-oneline-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=oneline)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/xpingan407-pixel/bounty-oneline-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=oneline)

`line.py` is 145 characters: one expression, stdlib only, reading numbers from stdin and printing a Unicode sparkline.

Usage:

```sh
python3 line.py
```

Example:

```sh
echo 3 1 4 1 5 9 2 6 5 3 5 | python3 line.py
▂▁▃▁▄█▁▅▄▂▄
```

Why it’s tight: no loops as statements, no slicing tables, one `chr()` offset instead of a literal string, and min/max guarded with `or 1` so flat series still print.
