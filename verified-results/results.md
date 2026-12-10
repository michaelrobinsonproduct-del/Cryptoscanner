# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T22:30:10.107258+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48662033359
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 176b5f6cca6e41a346ea0c3db4fb2d366d99eba6 (atomic ledger/results publication)
**Ledger generation:** 3727 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.05135 | 80.468 | 61.048 | +5.57% | +0.88% | 2.83x | 21.4 | 2026-12-10T22:30:05.624803+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.3156 | 79.453 | 71.985 | +11.44% | +1.68% | 0.91x | 19.0 | 2026-12-10T22:30:05.624803+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09924 | 76.317 | 86.530 | +5.50% | -0.59% | 0.27x | 13.1 | 2026-12-10T22:30:05.624803+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | CAP/USD | 0.100363 | 75.407 | 76.521 | +7.76% | +0.71% | 0.53x | 17.5 | 2026-12-10T22:30:05.624803+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | LTC/USD | 36.42 | 69.364 | 63.767 | +1.45% | +0.72% | 1.20x | 2.7 | 2026-12-10T22:30:05.624803+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 6 | FET/USD | 0.0888 | 38.143 | 44.812 | +2.19% | +0.23% | 0.22x | 22.6 | 2026-12-10T22:30:05.624803+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4632 | 33.165 | 33.971 | +1.71% | +0.12% | 0.86x | 21.2 | 2026-12-10T22:30:05.624803+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 86.530 | 0.09924 | -0.59% | 0.27x |
| 2 | CAP/USD | 76.521 | 0.100363 | +0.71% | 0.53x |
| 3 | GRASS/USD | 71.985 | 0.3156 | +1.68% | 0.91x |
| 4 | LTC/USD | 63.767 | 36.42 | +0.72% | 1.20x |
| 5 | APE/USD | 61.048 | 0.05135 | +0.88% | 2.83x |
| 6 | FET/USD | 44.812 | 0.0888 | +0.23% | 0.22x |
| 7 | PEARL/USD | 33.971 | 1.4632 | +0.12% | 0.86x |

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

- Persisted scans: 3727; predictions: 35050; observations: 2256678.
- Matured sampled outcomes across 1/6/24/48h: 99362; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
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

**Writer:** 48662033359 · **Generation:** 3727 · **Legacy run:** 48662033359
**Main quote time:** 2026-12-10T22:30:10.107258+00:00 · **Legacy report time:** 2026-12-10T22:30:57.979383+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05135 | 80.47 | +0.88% | 2.83x | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 2 | GRASS/USD | 0.3156 | 79.45 | +1.68% | 0.91x | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 3 | ALGO/USD | 0.09924 | 76.32 | -0.59% | 0.27x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 4 | CAP/USD | 0.100363 | 75.41 | +0.71% | 0.53x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 5 | LTC/USD ⭐ | 36.42 | 69.36 | +0.72% | 1.20x | STRONG 80/100 | HIGH 62/100 | Watch |
| 6 | FET/USD | 0.0888 | 38.14 | +0.23% | 0.22x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 7 | PEARL/USD | 1.4632 | 33.16 | +0.12% | 0.86x | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05124 | 81.61 | +0.88% | 2.83x | 6827 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 36.41 | 61.02 | +0.72% | 1.20x | 13918 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** APE/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
