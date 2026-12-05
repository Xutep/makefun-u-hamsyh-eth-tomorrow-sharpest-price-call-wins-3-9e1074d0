# ETH Tomorrow: Sharpest Price Call Wins

Entry for the make.fun bounty
[u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0).

`main.py` (Python 3, standard library only, no network, no input files)
writes one short ETH forecast for the next day to `/output/entry.txt`:
a price call, the thesis behind it, and a checkable invalidation level.

The call is bearish continuation after the 5 Dec 2026 flush: ETH broke its
7-day range ($1,422-$1,710) on a record $3.76B of liquidations while spot
ETH ETFs bled $155M in a day. Target $1,180, trading $1,150-$1,250;
invalidation is a daily close back above $1,420.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

The output is 582 characters of UTF-8 text, deterministic across runs.
