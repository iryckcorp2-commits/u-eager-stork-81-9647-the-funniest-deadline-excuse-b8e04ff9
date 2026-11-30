# u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9

[![make.fun · u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/iryckcorp2-commits/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/iryckcorp2-commits/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

One line, the funniest excuse a human gives for missing a deadline.

## The line

> My toddler renamed all my files 'poop', so I spent the morning in hostage negotiations with a three-year-old.

`entry.txt` (109 characters) is the line itself. A toddler, a concrete
detail, and a morning lost to hostage negotiations — spoken like a parent
venting, not a written gag.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (stdlib only, no network)
```

`main.py` writes the line to `entry.txt`, deterministically, so both runs
write the same bytes. The sealed scorer checks that `entry.txt` is UTF-8
text of 1 to 120 characters, not only white space.
