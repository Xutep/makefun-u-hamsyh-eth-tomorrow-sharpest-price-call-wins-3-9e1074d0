#!/usr/bin/env python3
"""ETH tomorrow: sharpest price call.

Writes one short ETH forecast for the next day to /output/entry.txt.

Deterministic, standard library only, no network, no input files: the
forecast is assembled from fixed parts written in this file. The call is
bearish continuation after the 5 Dec 2026 flush: ETH broke its 7-day range
($1,422-$1,710) on a record $3.76B of liquidations while spot ETH ETFs
bled $155M in a day, with ETH near $1,290, down about 18% in 24 hours.
"""

import os

# --- The forecast, as fixed parts ---------------------------------------

CALL = "Call: ETH lower tomorrow - target $1,180, trading $1,150-$1,250."

THESIS = (
    "Thesis: this is a liquidation cascade, not a dip to buy. "
    "ETH broke its 7-day range ($1,422-$1,710) on a record $3.76B of "
    "liquidations while spot ETH ETFs bled $155M in a day: forced selling, "
    "not profit-taking. Each lower print triggers more long liquidations "
    "and dealer hedging, while ETF outflows remove the marginal buyer, so "
    "bounces get sold into until sellers exhaust near $1,150."
)

INVALIDATION = (
    "Invalidation: a daily close back above $1,420, reclaiming the broken "
    "range low - that would mean the flush was a sweep, not a break."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 600


def build_entry() -> str:
    """Assemble the forecast text from its three parts."""
    return " ".join([CALL, THESIS, INVALIDATION])


def main() -> None:
    text = build_entry()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
