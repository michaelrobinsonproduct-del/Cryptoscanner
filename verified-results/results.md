# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T08:39:22.597692+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49754643226
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9d411a6de044732903bbead5c1a489134ff7daa4 (atomic ledger/results publication)
**Ledger generation:** 4359 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 150.8409 | 91.853 | 83.518 | +4.45% | +0.33% | 1.67x | 5.3 | 2026-12-16T08:39:16.539000+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 23.99 | 86.243 | 73.574 | +4.22% | -0.26% | 2.39x | 10.8 | 2026-12-16T08:39:16.539000+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.556e-06 | 79.281 | 60.896 | +2.86% | +0.68% | 5.74x | 5.6 | 2026-12-16T08:39:16.539000+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 63.96 | 76.299 | 75.216 | +3.11% | -0.06% | 1.14x | 3.1 | 2026-12-16T08:39:16.539000+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XMR/USD | 356.86 | 73.527 | 63.672 | +2.16% | -0.54% | 2.25x | 12.9 | 2026-12-16T08:39:16.539000+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 6 | LTC/USD | 41.96 | 66.049 | 75.886 | +3.32% | -0.66% | 0.35x | 4.8 | 2026-12-16T08:39:16.539000+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SOL/USD | 55.59 | 65.047 | 63.933 | +1.40% | +0.07% | 1.08x | 1.8 | 2026-12-16T08:39:16.539000+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.8175 | 64.978 | 66.080 | +7.85% | +0.72% | 0.53x | 25.7 | 2026-12-16T08:39:16.539000+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | FARTCOIN/USD | 0.06025 | 63.833 | 60.758 | +3.59% | +0.89% | 0.86x | 10.0 | 2026-12-16T08:39:16.539000+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1439 | 63.337 | 61.691 | +4.81% | +0.14% | 1.10x | 6.9 | 2026-12-16T08:39:16.539000+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0442635 | 58.604 | 45.453 | +0.41% | -0.03% | 2.33x | 0.1 | 2026-12-16T08:39:16.539000+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ETH/USD | 1382.71 | 57.923 | 56.766 | +0.26% | -0.10% | 1.17x | 0.1 | 2026-12-16T08:39:16.539000+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 83.518 | 150.8409 | +0.33% | 1.67x |
| 2 | LTC/USD | 75.886 | 41.96 | -0.66% | 0.35x |
| 3 | HYPE/USD | 75.216 | 63.96 | -0.06% | 1.14x |
| 4 | VVV/USD | 73.574 | 23.99 | -0.26% | 2.39x |
| 5 | TRUMP/USD | 66.080 | 0.8175 | +0.72% | 0.53x |
| 6 | SOL/USD | 63.933 | 55.59 | +0.07% | 1.08x |
| 7 | XMR/USD | 63.672 | 356.86 | -0.54% | 2.25x |
| 8 | PONS/USD | 61.691 | 0.1439 | +0.14% | 1.10x |
| 9 | PEPE/USD | 60.896 | 3.556e-06 | +0.68% | 5.74x |
| 10 | FARTCOIN/USD | 60.758 | 0.06025 | +0.89% | 0.86x |
| 11 | ETH/USD | 56.766 | 1382.71 | -0.10% | 1.17x |
| 12 | XDG/USD | 45.453 | 0.0442635 | -0.03% | 2.33x |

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

- Persisted scans: 4359; predictions: 42202; observations: 2635437.
- Matured sampled outcomes across 1/6/24/48h: 124097; gap abstentions: 39541. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49754643226 · **Generation:** 4359 · **Legacy run:** 49754643226
**Main quote time:** 2026-12-16T08:39:22.597692+00:00 · **Legacy report time:** 2026-12-16T08:39:49.018830+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 150.8409 | 91.85 | +0.33% | 1.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 23.99 | 86.24 | -0.26% | 2.39x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.556e-06 | 79.28 | +0.68% | 5.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD | 63.96 | 76.30 | -0.06% | 1.14x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 5 | XMR/USD | 356.86 | 73.53 | -0.54% | 2.25x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 6 | LTC/USD | 41.96 | 66.05 | -0.66% | 0.35x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 7 | SOL/USD ⭐ | 55.59 | 65.05 | +0.07% | 1.08x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 8 | TRUMP/USD | 0.8175 | 64.98 | +0.72% | 0.53x | MODERATE 52/100 | EXTREME 87/100 | Do nothing |
| 9 | FARTCOIN/USD | 0.06025 | 63.83 | +0.89% | 0.86x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 10 | PONS/USD ⭐ | 0.1439 | 63.34 | +0.14% | 1.10x | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |
| 11 | XDG/USD | 0.0442635 | 58.60 | -0.03% | 2.33x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 12 | ETH/USD | 1382.71 | 57.92 | -0.10% | 1.17x | WEAK 39/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 150.7625 | 88.66 | +0.33% | 1.67x | 8627 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | PENGU/USD | 0.003126 | 77.62 | +0.55% | 2.79x | 2709 | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.552e-06 | 76.93 | +0.68% | 5.74x | 5144 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PONS/USD ⭐ | 0.1439 | 71.71 | +0.14% | 1.10x | 5490 | MODERATE 66/100 | VERY_HIGH 80/100 | Watch |
| 5 | SOL/USD ⭐ | 55.6 | 65.99 | +0.07% | 1.08x | 29504 | MODERATE 68/100 | HIGH 62/100 | Watch |
| 6 | BASED/USD | 0.05106 | 65.99 | +0.10% | 1.22x | 4417 | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** TAO/USD, PEPE/USD, SOL/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
