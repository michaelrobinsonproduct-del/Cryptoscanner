# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T20:25:28.742920+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49895444619
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 87898e7f9a33b79fb6fd3b87ea7cb3b7b5dc4bd2 (atomic ledger/results publication)
**Ledger generation:** 4419 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.757 | 89.425 | 90.206 | +7.55% | -0.92% | 1.38x | 8.9 | 2026-12-16T20:25:22.026712+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.31 | 86.195 | 68.655 | +2.06% | +0.51% | 4.44x | 1.6 | 2026-12-16T20:25:22.026712+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 150.6321 | 85.903 | 81.715 | +4.31% | -0.33% | 1.59x | 6.9 | 2026-12-16T20:25:22.026712+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 634.27 | 85.018 | 72.306 | +2.80% | -0.46% | 4.92x | 4.6 | 2026-12-16T20:25:22.026712+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SENT/USD | 0.02485 | 78.635 | 69.756 | +9.58% | -1.22% | 4.58x | 12.5 | 2026-12-16T20:25:22.026712+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 6 | ZRO/USD | 0.641 | 78.076 | 72.504 | +6.30% | -0.62% | 1.87x | 15.6 | 2026-12-16T20:25:22.026712+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | FARTCOIN/USD | 0.06202 | 73.410 | 75.795 | +6.64% | -0.03% | 0.78x | 12.9 | 2026-12-16T20:25:22.026712+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1006 | 71.950 | 71.020 | +4.36% | -0.30% | 1.24x | 10.0 | 2026-12-16T20:25:22.026712+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.568e-06 | 59.255 | 63.512 | +3.21% | -0.33% | 0.74x | 5.6 | 2026-12-16T20:25:22.026712+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LTC/USD | 41.04 | 55.733 | 59.974 | +1.06% | -0.22% | 0.69x | 4.9 | 2026-12-16T20:25:22.026712+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | INJ/USD | 4.705 | 47.895 | 35.433 | +0.62% | -0.51% | 4.24x | 8.5 | 2026-12-16T20:25:22.026712+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 12 | POL/USD | 0.05733 | 46.658 | 37.949 | +1.18% | +0.00% | 1.87x | 7.0 | 2026-12-16T20:25:22.026712+00:00 | Not calibrated | MODERATE 58/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 90.206 | 24.757 | -0.92% | 1.38x |
| 2 | TAO/USD | 81.715 | 150.6321 | -0.33% | 1.59x |
| 3 | FARTCOIN/USD | 75.795 | 0.06202 | -0.03% | 0.78x |
| 4 | ZRO/USD | 72.504 | 0.641 | -0.62% | 1.87x |
| 5 | ZEC/USD | 72.306 | 634.27 | -0.46% | 4.92x |
| 6 | ENA/USD | 71.020 | 0.1006 | -0.30% | 1.24x |
| 7 | SENT/USD | 69.756 | 0.02485 | -1.22% | 4.58x |
| 8 | HYPE/USD | 68.655 | 63.31 | +0.51% | 4.44x |
| 9 | PEPE/USD | 63.512 | 3.568e-06 | -0.33% | 0.74x |
| 10 | LTC/USD | 59.974 | 41.04 | -0.22% | 0.69x |
| 11 | POL/USD | 37.949 | 0.05733 | +0.00% | 1.87x |
| 12 | INJ/USD | 35.433 | 4.705 | -0.51% | 4.24x |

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

- Persisted scans: 4419; predictions: 42913; observations: 2671472.
- Matured sampled outcomes across 1/6/24/48h: 126296; gap abstentions: 40327. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49895444619 · **Generation:** 4419 · **Legacy run:** 49895444619
**Main quote time:** 2026-12-16T20:25:28.742920+00:00 · **Legacy report time:** 2026-12-16T20:26:02.481846+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.757 | 89.42 | -0.92% | 1.38x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.31 | 86.19 | +0.51% | 4.44x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD | 150.6321 | 85.90 | -0.33% | 1.59x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 634.27 | 85.02 | -0.46% | 4.92x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | SENT/USD | 0.02485 | 78.63 | -1.22% | 4.58x | MODERATE 64/100 | VERY_HIGH 83/100 | Do nothing |
| 6 | ZRO/USD | 0.641 | 78.08 | -0.62% | 1.87x | MODERATE 54/100 | VERY_HIGH 72/100 | Watch |
| 7 | FARTCOIN/USD | 0.06202 | 73.41 | -0.03% | 0.78x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 8 | ENA/USD | 0.1006 | 71.95 | -0.30% | 1.24x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 9 | PEPE/USD | 3.568e-06 | 59.26 | -0.33% | 0.74x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | LTC/USD | 41.04 | 55.73 | -0.22% | 0.69x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | INJ/USD | 4.705 | 47.90 | -0.51% | 4.24x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 12 | POL/USD | 0.05733 | 46.66 | +0.00% | 1.87x | MODERATE 58/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.34 | 80.55 | +0.51% | 4.44x | 15565 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TRUMP/USD | 0.7865 | 74.52 | +0.55% | 1.59x | 5783 | STRONG 82/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
