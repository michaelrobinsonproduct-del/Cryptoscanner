# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T04:23:46.480188+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49717302152
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 05bc00963dd766ee7db1d52e00c3174c9293abb3 (atomic ledger/results publication)
**Ledger generation:** 4335 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 42.28 | 105.257 | 82.604 | +4.11% | +1.53% | 4.73x | 2.4 | 2026-12-16T04:23:38.786147+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 24.454 | 98.484 | 84.130 | +6.24% | +0.92% | 1.98x | 18.0 | 2026-12-16T04:23:38.786147+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 45065.9 | 83.913 | 68.078 | +1.87% | +0.17% | 3.54x | 0.0 | 2026-12-16T04:23:38.786147+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TAO/USD | 151.7242 | 81.177 | 87.784 | +5.06% | +0.36% | 0.16x | 5.3 | 2026-12-16T04:23:38.786147+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SOL/USD | 55.97 | 75.556 | 68.791 | +2.10% | +0.00% | 1.68x | 1.8 | 2026-12-16T04:23:38.786147+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1407.69 | 74.957 | 69.445 | +2.07% | +0.05% | 1.53x | 0.1 | 2026-12-16T04:23:38.786147+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 7 | FARTCOIN/USD | 0.06145 | 74.372 | 76.191 | +5.66% | -0.42% | 1.03x | 8.1 | 2026-12-16T04:23:38.786147+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XMR/USD | 355.86 | 71.321 | 63.907 | +1.88% | +0.31% | 1.59x | 8.4 | 2026-12-16T04:23:38.786147+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | PONS/USD | 0.1471 | 66.449 | 72.994 | +7.14% | -0.14% | 0.41x | 6.8 | 2026-12-16T04:23:38.786147+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | HYPE/USD | 63.44 | 64.178 | 69.336 | +2.27% | +0.09% | 0.44x | 3.2 | 2026-12-16T04:23:38.786147+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.044906 | 59.624 | 56.738 | +1.87% | -0.29% | 1.43x | 0.1 | 2026-12-16T04:23:38.786147+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XRP/USD | 0.74704 | 58.758 | 61.211 | +0.90% | +0.14% | 0.69x | 0.1 | 2026-12-16T04:23:38.786147+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 87.784 | 151.7242 | +0.36% | 0.16x |
| 2 | VVV/USD | 84.130 | 24.454 | +0.92% | 1.98x |
| 3 | LTC/USD | 82.604 | 42.28 | +1.53% | 4.73x |
| 4 | FARTCOIN/USD | 76.191 | 0.06145 | -0.42% | 1.03x |
| 5 | PONS/USD | 72.994 | 0.1471 | -0.14% | 0.41x |
| 6 | ETH/USD | 69.445 | 1407.69 | +0.05% | 1.53x |
| 7 | HYPE/USD | 69.336 | 63.44 | +0.09% | 0.44x |
| 8 | SOL/USD | 68.791 | 55.97 | +0.00% | 1.68x |
| 9 | XBT/USD | 68.078 | 45065.9 | +0.17% | 3.54x |
| 10 | XMR/USD | 63.907 | 355.86 | +0.31% | 1.59x |
| 11 | XRP/USD | 61.211 | 0.74704 | +0.14% | 0.69x |
| 12 | XDG/USD | 56.738 | 0.044906 | -0.29% | 1.43x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 4335; predictions: 41914; observations: 2621094.
- Matured sampled outcomes across 1/6/24/48h: 123527; gap abstentions: 39052. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49717302152 · **Generation:** 4335 · **Legacy run:** 49717302152
**Main quote time:** 2026-12-16T04:23:46.480188+00:00 · **Legacy report time:** 2026-12-16T04:24:09.807512+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.28 | 105.26 | +1.53% | 4.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.454 | 98.48 | +0.92% | 1.98x | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 45065.9 | 83.91 | +0.17% | 3.54x | STRONG 97/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD | 151.7242 | 81.18 | +0.36% | 0.16x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 5 | SOL/USD | 55.97 | 75.56 | +0.00% | 1.68x | STRONG 73/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD ⭐ | 1407.69 | 74.96 | +0.05% | 1.53x | STRONG 82/100 | HIGH 55/100 | Watch |
| 7 | FARTCOIN/USD | 0.06145 | 74.37 | -0.42% | 1.03x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 8 | XMR/USD | 355.86 | 71.32 | +0.31% | 1.59x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 9 | PONS/USD | 0.1471 | 66.45 | -0.14% | 0.41x | WEAK 38/100 | EXTREME 88/100 | Do nothing |
| 10 | HYPE/USD | 63.44 | 64.18 | +0.09% | 0.44x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD | 0.044906 | 59.62 | -0.29% | 1.43x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 12 | XRP/USD | 0.74704 | 58.76 | +0.14% | 0.69x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.38 | 100.00 | +1.53% | 4.73x | 19397 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.454 | 88.35 | +0.92% | 1.98x | 9571 | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 45069.5 | 82.99 | +0.17% | 3.54x | 188732 | STRONG 96/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1407.79 | 79.03 | +0.05% | 1.53x | 44354 | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | TRUMP/USD | 0.8006 | 75.69 | +1.00% | 1.26x | 4225 | MODERATE 63/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** LTC/USD, VVV/USD, XBT/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
