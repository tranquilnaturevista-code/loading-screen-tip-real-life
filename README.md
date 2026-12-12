# Funniest Loading Screen Tip for Real Life Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/tranquilnaturevista-code/loading-screen-tip-real-life/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/tranquilnaturevista-code/loading-screen-tip-real-life/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

Entry for the make.fun bounty [Funniest Loading Screen Tip for Real Life Wins](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb) ($2, 10 paid places, free to enter).

## What it does

`main.py` deterministically writes one loading-screen tip to
`/output/entry.txt` (a single sentence, at most 25 words,
within the 1-160 character UTF-8 gate):

> Tip: Check for toilet paper before you sit; optimism is not absorbent.

The tip picks a small, universally familiar adult indignity
over generic tiredness, keeps the second-person fake-helpful
loading-screen voice, and turns once on a single word —
"absorbent" — so it lands on a first read and stays quotable.
Its short length also helps the smaller-text tie-break.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT - see [LICENSE](LICENSE).
