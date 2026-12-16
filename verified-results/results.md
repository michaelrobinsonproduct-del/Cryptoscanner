# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T04:10:47.713821+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49715220140
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1edcf12ad0d49d94bbe2b264ed1e833e7068a125 (atomic ledger/results publication)
**Ledger generation:** 4334 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 42.27 | 102.857 | 80.062 | +4.09% | +1.56% | 3.56x | 7.1 | 2026-12-16T04:10:38.416498+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.5364 | 79.739 | 63.432 | +1.34% | +0.26% | 7.56x | 1.9 | 2026-12-16T04:10:38.416498+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 24.185 | 78.697 | 82.424 | +5.07% | +0.83% | 0.21x | 3.7 | 2026-12-16T04:10:38.416498+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TAO/USD | 151.2744 | 78.131 | 86.134 | +4.75% | +0.10% | 0.15x | 4.3 | 2026-12-16T04:10:38.416498+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 44946.8 | 74.769 | 66.193 | +1.60% | +0.56% | 1.58x | 0.0 | 2026-12-16T04:10:38.416498+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ZBCN/USD | 0.001509 | 71.250 | 68.216 | +8.25% | -2.39% | 3.02x | 19.9 | 2026-12-16T04:10:38.416498+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | SOL/USD | 55.81 | 69.650 | 66.745 | +1.81% | +0.20% | 1.19x | 1.8 | 2026-12-16T04:10:38.416498+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XRP/USD | 0.7453 | 68.400 | 59.566 | +0.66% | +0.30% | 1.73x | 0.1 | 2026-12-16T04:10:38.416498+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1403.3 | 67.155 | 67.217 | +1.75% | +0.28% | 0.85x | 0.1 | 2026-12-16T04:10:38.416498+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1469 | 64.530 | 69.586 | +6.99% | +0.07% | 0.46x | 13.6 | 2026-12-16T04:10:38.416498+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | TRUMP/USD | 0.7964 | 62.146 | 63.714 | +5.07% | +0.34% | 0.67x | 8.8 | 2026-12-16T04:10:38.416498+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | XMR/USD | 356.97 | 61.383 | 66.566 | +2.19% | +0.38% | 0.29x | 7.6 | 2026-12-16T04:10:38.416498+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 86.134 | 151.2744 | +0.10% | 0.15x |
| 2 | VVV/USD | 82.424 | 24.185 | +0.83% | 0.21x |
| 3 | LTC/USD | 80.062 | 42.27 | +1.56% | 3.56x |
| 4 | PONS/USD | 69.586 | 0.1469 | +0.07% | 0.46x |
| 5 | ZBCN/USD | 68.216 | 0.001509 | -2.39% | 3.02x |
| 6 | ETH/USD | 67.217 | 1403.3 | +0.28% | 0.85x |
| 7 | SOL/USD | 66.745 | 55.81 | +0.20% | 1.19x |
| 8 | XMR/USD | 66.566 | 356.97 | +0.38% | 0.29x |
| 9 | XBT/USD | 66.193 | 44946.8 | +0.56% | 1.58x |
| 10 | TRUMP/USD | 63.714 | 0.7964 | +0.34% | 0.67x |
| 11 | SUI/USD | 63.432 | 0.5364 | +0.26% | 7.56x |
| 12 | XRP/USD | 59.566 | 0.7453 | +0.30% | 1.73x |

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

- Persisted scans: 4334; predictions: 41902; observations: 2620497.
- Matured sampled outcomes across 1/6/24/48h: 123503; gap abstentions: 39017. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49715220140 · **Generation:** 4334 · **Legacy run:** 49715220140
**Main quote time:** 2026-12-16T04:10:47.713821+00:00 · **Legacy report time:** 2026-12-16T04:11:14.700395+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.27 | 102.86 | +1.56% | 3.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD | 0.5364 | 79.74 | +0.26% | 7.56x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 24.185 | 78.70 | +0.83% | 0.21x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 4 | TAO/USD | 151.2744 | 78.13 | +0.10% | 0.15x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD ⭐ | 44946.8 | 74.77 | +0.56% | 1.58x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 6 | ZBCN/USD | 0.001509 | 71.25 | -2.39% | 3.02x | MODERATE 61/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | SOL/USD ⭐ | 55.81 | 69.65 | +0.20% | 1.19x | STRONG 70/100 | HIGH 62/100 | Watch |
| 8 | XRP/USD | 0.7453 | 68.40 | +0.30% | 1.73x | STRONG 79/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD | 1403.3 | 67.16 | +0.28% | 0.85x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 10 | PONS/USD | 0.1469 | 64.53 | +0.07% | 0.46x | MODERATE 47/100 | EXTREME 88/100 | Do nothing |
| 11 | TRUMP/USD | 0.7964 | 62.15 | +0.34% | 0.67x | MODERATE 61/100 | VERY_HIGH 75/100 | Watch |
| 12 | XMR/USD | 356.97 | 61.38 | +0.38% | 0.29x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.18 | 100.00 | +1.56% | 3.56x | 19297 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 44944.1 | 75.08 | +0.56% | 1.58x | 189860 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 55.8 | 71.23 | +0.20% | 1.19x | 30935 | STRONG 71/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD | 0.0449287 | 69.23 | +0.29% | 1.06x | 6467 | STRONG 70/100 | HIGH 62/100 | Watch |

**Same-run overlap:** LTC/USD, XBT/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
