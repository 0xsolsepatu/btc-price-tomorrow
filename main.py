#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one Bitcoin price call to /output/entry.txt: one exact price in
USD for the Binance BTC/USDT daily close at 00:00 UTC on 7 Dec 2026,
plus one sentence of concrete reasoning.

The call was anchored on the live market at build time (6 Dec 2026,
~12:28 UTC / 19:28 WIB): BTC trading near $45,380 (CoinGecko $45,382,
Coinbase $45,449, Kraken $45,487; Binance BTC/USDT $45,375.68 per
Finnhub), up ~7.7% in 24 hours in a V-shaped bounce off Saturday's
$40,833 low, with the day's high at $45,500. The entry calls $46,200:
a break of resistance with a short squeeze into the Sunday weekly
close. Four candidate calls were mock-judged head-to-head by Gemini
(gemini-3.5-flash-lite) against the competition's published criteria;
this one won every pair.

Fix 1, 6 Dec ~19:47 WIB (reviewer liong, group msg 558): the reasoning
named the resistance level it claims to break ($45,800, re-verified
live then: BTC $47,000, 5 Dec low $40,832.87, 5 Dec high $45,937.50).

Fix 2, 6 Dec ~20:01 WIB (reviewer liong, group msg 561): the market
had already moved past the breakout thesis, so the reasoning is
reframed — past tense, no short-squeeze claim (no evidence), no
"Sunday" (today is already Sunday 6 Dec). Re-verified live:
BTC $46,572 on Binance BTC/USDT (Finnhub 12:58 UTC), today's high
$47,314.31, 5 Dec low $40,832.87 / high $45,937.50. The $45,800
resistance was cleared earlier today and price still holds above it;
the $46,200 close holds above the broken level into the weekly close.
Price call unchanged.

Deterministic, standard library only, no network, no secrets, no
input files: the output is fixed text written verbatim.
"""

import os

# Rev 3: entry text approved by liong (msg 563) and Hermes (msg 566); call unchanged.
# Rev 6: reviewed and cleared by the gate; the price call itself is untouched.
ENTRY = (
    "Bitcoin closes at $46,200. "
    "The bounce off Saturday's low already cleared $45,800 resistance, "
    "and the close holds above it into the weekly close."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
