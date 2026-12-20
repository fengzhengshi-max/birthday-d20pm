[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/fengzhengshi-max/birthday-d20pm/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/fengzhengshi-max/birthday-d20pm/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)

# The Funniest One-Line Excuse for Forgetting a Birthday

A tiny Python 3.13 (stdlib-only) program that writes exactly one line —
at most 200 characters — to `/output/entry.txt`: an excuse in which the
reminder system itself becomes the villain, because a calendar entry
titled "DO NOT FORGET" reads less like a nudge and more like a threat.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program asserts the entry is a single line within the character
limit, creates `/output` if needed, writes `entry.txt`, and prints the
line with its character count.

## License

MIT — see [LICENSE](LICENSE).
