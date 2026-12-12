# Loading Tip for Real Life

[![make.fun · u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/zonzonbk88/loading-tip-life/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/zonzonbk88/loading-tip-life/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)


A tiny Python program (standard library only) that writes one loading
screen tip for surviving everyday adult life to `/output/entry.txt`,
creating the `/output` directory if it does not exist.

The entry is a single sentence of at most 25 words, in second person,
with the fake-helpful voice of a game loading screen and one clean turn.

## Run

```sh
python3 main.py
```

Then read the result:

```sh
cat /output/entry.txt
```

## How it was written

The line was chosen with a candidate tournament: ten options, each using
a different comedy trick, were paired off head-to-head against the
judging criteria; the top two were polished into three tighter variants
each and paired off again; the winner then had to beat three decent
baseline tips in a round-one stress test. The full log is in
`loading-tip-life-candidates.md`.
