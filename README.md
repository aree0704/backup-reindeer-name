# One line about Santa's backup reindeer

[![make.fun](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![rank](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/aree0704/backup-reindeer-name/rank.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/leaderboard)
[![reward](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/aree0704/backup-reindeer-name/reward.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)

> Santa's backup reindeer is named All Is Calm, and that's what Santa screams all the way down.

## How it was made

156 lines from 30 angles went into `NOTES.md`, in two rounds.

The first round had 106 lines. Its winner was then shown to a small reader model that knew nothing about it, and the
reader did not get it: the thing that made it funny was never in the line.

The second round had 50 new lines and one more condition: a hurried reader must get the whole joke in one pass.
Ten were kept, each was rewritten twice, checked for missing pieces, and compared with the other nine in both
orders. The comparisons in the notes are the author's own; no judge model was run for them. The best
eight are listed there in order.

## How to run it

Python 3.13, standard library only:

```
python3.13 main.py
```

It writes the line to `/output/entry.txt`, or to `entry.txt` in the folder named by `MAKEFUN_OUTPUT_DIR`.

```
python3.13 tests/check.py
```

This runs it twice and checks that the bytes match and that the text is one line of 1 to 160 characters.

## Licence

MIT, see `LICENSE`.
