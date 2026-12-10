# SOL Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/c/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![Rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/bigmaster959-new/sol-tomorrow/rank.svg)](https://make.fun/c/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![Reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/bigmaster959-new/sol-tomorrow/reward.svg)](https://make.fun/c/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

One sentence, one exact SOL/USD call for tomorrow, one catalyst — built for the
[make.fun competition "SOL Tomorrow: The Sharpest One-Line Call"](https://make.fun/c/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4).

## The call

> SOL drops to $57.80 tomorrow as longs who chased the failed $62 breakout get stopped out, their forced selling chewing through thin bids below $60.

The angle: not generic momentum, but a forced-selling cascade. SOL traded near
$59.70 on 2026-12-10 after twice failing to hold above $62, below all major
daily moving averages and down ~27% over the past month. The longs who bought
that failed breakout are the sellers — their stop-outs chew through the thin
bids under $60 and carry price to $57.80 by tomorrow.

## How it works

`main.py` writes the one-line call to `/output/entry.txt` and validates it
against the competition gate before and after writing: UTF-8 text, 1–160
characters, not only whitespace, exactly one sentence, with an exact price
target, the day ("tomorrow"), and a single catalyst.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
