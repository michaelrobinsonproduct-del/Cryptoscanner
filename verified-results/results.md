# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T04:34:33.690826+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49718648909
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0802c143d83921fba9c400d990fbd56db2002c37 (atomic ledger/results publication)
**Ledger generation:** 4336 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.184 | 96.388 | 80.026 | +5.07% | +0.55% | 2.36x | 9.1 | 2026-12-16T04:34:25.925171+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | FARTCOIN/USD | 0.06159 | 91.985 | 77.202 | +5.90% | +0.33% | 2.31x | 9.8 | 2026-12-16T04:34:25.925171+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | LTC/USD | 42.47 | 91.673 | 84.704 | +4.58% | +0.21% | 1.59x | 4.7 | 2026-12-16T04:34:25.925171+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 44973.3 | 81.901 | 66.613 | +1.66% | +0.06% | 7.25x | 0.0 | 2026-12-16T04:34:25.925171+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1405.26 | 79.265 | 68.212 | +1.89% | +0.03% | 2.09x | 0.1 | 2026-12-16T04:34:25.925171+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TAO/USD | 151.007 | 76.835 | 83.598 | +4.57% | -0.01% | 0.33x | 6.8 | 2026-12-16T04:34:25.925171+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SOL/USD | 55.84 | 75.230 | 67.129 | +1.86% | +0.11% | 1.76x | 1.8 | 2026-12-16T04:34:25.925171+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.8002 | 70.916 | 65.443 | +5.57% | -0.13% | 1.61x | 12.5 | 2026-12-16T04:34:25.925171+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | PONS/USD | 0.1483 | 69.245 | 69.660 | +8.01% | +0.68% | 0.62x | 13.5 | 2026-12-16T04:34:25.925171+00:00 | Not calibrated | MODERATE 60/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | HYPE/USD | 63.22 | 62.767 | 67.638 | +1.92% | +0.13% | 0.45x | 1.6 | 2026-12-16T04:34:25.925171+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5376 | 61.882 | 64.069 | +1.57% | +0.64% | 0.46x | 3.7 | 2026-12-16T04:34:25.925171+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0447826 | 59.913 | 54.151 | +1.59% | +0.05% | 1.55x | 0.3 | 2026-12-16T04:34:25.925171+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 84.704 | 42.47 | +0.21% | 1.59x |
| 2 | TAO/USD | 83.598 | 151.007 | -0.01% | 0.33x |
| 3 | VVV/USD | 80.026 | 24.184 | +0.55% | 2.36x |
| 4 | FARTCOIN/USD | 77.202 | 0.06159 | +0.33% | 2.31x |
| 5 | PONS/USD | 69.660 | 0.1483 | +0.68% | 0.62x |
| 6 | ETH/USD | 68.212 | 1405.26 | +0.03% | 2.09x |
| 7 | HYPE/USD | 67.638 | 63.22 | +0.13% | 0.45x |
| 8 | SOL/USD | 67.129 | 55.84 | +0.11% | 1.76x |
| 9 | XBT/USD | 66.613 | 44973.3 | +0.06% | 7.25x |
| 10 | TRUMP/USD | 65.443 | 0.8002 | -0.13% | 1.61x |
| 11 | SUI/USD | 64.069 | 0.5376 | +0.64% | 0.46x |
| 12 | XDG/USD | 54.151 | 0.0447826 | +0.05% | 1.55x |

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

- Persisted scans: 4336; predictions: 41926; observations: 2621691.
- Matured sampled outcomes across 1/6/24/48h: 123563; gap abstentions: 39076. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49718648909 · **Generation:** 4336 · **Legacy run:** 49718648909
**Main quote time:** 2026-12-16T04:34:33.690826+00:00 · **Legacy report time:** 2026-12-16T04:35:01.062362+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.184 | 96.39 | +0.55% | 2.36x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FARTCOIN/USD ⭐ | 0.06159 | 91.99 | +0.33% | 2.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 42.47 | 91.67 | +0.21% | 1.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 44973.3 | 81.90 | +0.06% | 7.25x | STRONG 96/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1405.26 | 79.27 | +0.03% | 2.09x | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | TAO/USD | 151.007 | 76.83 | -0.01% | 0.33x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 7 | SOL/USD ⭐ | 55.84 | 75.23 | +0.11% | 1.76x | STRONG 83/100 | HIGH 55/100 | Watch |
| 8 | TRUMP/USD | 0.8002 | 70.92 | -0.13% | 1.61x | MODERATE 50/100 | VERY_HIGH 72/100 | Watch |
| 9 | PONS/USD | 0.1483 | 69.24 | +0.68% | 0.62x | MODERATE 60/100 | EXTREME 88/100 | Do nothing |
| 10 | HYPE/USD | 63.22 | 62.77 | +0.13% | 0.45x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.5376 | 61.88 | +0.64% | 0.46x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0447826 | 59.91 | +0.05% | 1.55x | MODERATE 65/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.51 | 98.30 | +0.21% | 1.59x | 19518 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.184 | 88.56 | +0.55% | 2.36x | 9535 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FARTCOIN/USD ⭐ | 0.06159 | 82.72 | +0.33% | 2.31x | 3623 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 44992.8 | 80.58 | +0.06% | 7.25x | 188096 | STRONG 95/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD ⭐ | 55.89 | 75.19 | +0.11% | 1.76x | 30660 | STRONG 83/100 | HIGH 55/100 | Watch |
| 6 | ZRX/USD | 0.06554 | 71.58 | +1.10% | 1.49x | 2108 | STRONG 76/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** VVV/USD, FARTCOIN/USD, LTC/USD, XBT/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
