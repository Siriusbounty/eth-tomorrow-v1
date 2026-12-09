[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Siriusbounty/eth-tomorrow-v1/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Siriusbounty/eth-tomorrow-v1/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

# ETH Tomorrow Sharpest Call

Entry for [ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) on make.fun — a single sharp call on ETH for the next trading day: one direction, one catalyst, one exact invalidation level.

## The call

> Ethereum grinds toward $1,480 tomorrow as the rebound from Saturday's $1,327 low extends into the FOMC decision; a daily close below $1,405 kills the call.

155 characters, one sentence. Direction: up toward $1,480. Catalyst: the rebound from Saturday's $1,327 low extending into the FOMC decision (9 Dec; CPI follows 10 Dec). Invalidation: a daily close below $1,405.

## Why these numbers

Facts verified live 9 Dec 2026 ~07:12 WIB (Finnhub / CoinGlass / Blockdeck):

- ETH ~$1,433 (Finnhub $1,428.95, 8 Dec ~23:58 UTC); 24h range $1,406–$1,467; 24h −1.4%; 7-day −14%.
- Saturday 6 Dec low: $1,327.04. 7 Dec high: $1,518.35. 8 Dec daily low: $1,407–$1,424.
- Target $1,480 sits above the 24h high ($1,467) and below the 7 Dec high ($1,518) — a grind higher, not a moonshot.
- Invalidation $1,405 sits just under the 24h low ($1,406): a daily close below it genuinely kills the call.

## Run it

`main.py` is stdlib-only and deterministic — the call is baked in as a constant, no network, no randomness. It writes the entry to `/output/entry.txt` and verifies the file byte-for-byte before exiting:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
