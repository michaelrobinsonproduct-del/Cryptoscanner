# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T02:18:36.687065+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50952051866
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b2fccb4a5f682b72d6acdb733a1816a06e729492 (atomic ledger/results publication)
**Ledger generation:** 4957 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15627 | 98.004 | 88.681 | +5.82% | +2.22% | 0.82x | 14.1 | 2026-12-22T02:18:30.268019+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.0974 | 75.514 | 56.682 | +1.05% | +0.77% | 15.93x | 11.3 | 2026-12-22T02:18:30.268019+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | LTC/USD | 41.88 | 72.042 | 56.324 | +0.53% | +0.14% | 5.19x | 2.4 | 2026-12-22T02:18:30.268019+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | BCH/USD | 180.2 | 63.528 | 50.022 | +2.13% | -0.30% | 8.89x | 3.3 | 2026-12-22T02:18:30.268019+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | FET/USD | 0.0802 | 48.768 | 33.146 | +1.52% | +0.12% | 2.91x | 25.0 | 2026-12-22T02:18:30.268019+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | SYRUP/USD | 0.06183 | 42.016 | 39.055 | +2.06% | -0.26% | 1.43x | 14.6 | 2026-12-22T02:18:30.268019+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002602 | 39.217 | 33.907 | +0.46% | +0.19% | 1.43x | 3.8 | 2026-12-22T02:18:30.268019+00:00 | Not calibrated | MODERATE 55/100 | HIGH 60/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.70704 | 33.824 | 34.223 | +0.36% | +0.08% | 0.92x | 22.5 | 2026-12-22T02:18:30.268019+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | OP/USD | 0.05877 | 24.108 | 30.888 | +0.63% | +0.09% | 0.28x | 10.2 | 2026-12-22T02:18:30.268019+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 88.681 | 0.15627 | +2.22% | 0.82x |
| 2 | ALGO/USD | 56.682 | 0.0974 | +0.77% | 15.93x |
| 3 | LTC/USD | 56.324 | 41.88 | +0.14% | 5.19x |
| 4 | BCH/USD | 50.022 | 180.2 | -0.30% | 8.89x |
| 5 | SYRUP/USD | 39.055 | 0.06183 | -0.26% | 1.43x |
| 6 | DGAI/USD | 34.223 | 0.70704 | +0.08% | 0.92x |
| 7 | PUMP/USD | 33.907 | 0.002602 | +0.19% | 1.43x |
| 8 | FET/USD | 33.146 | 0.0802 | +0.12% | 2.91x |
| 9 | OP/USD | 30.888 | 0.05877 | +0.09% | 0.28x |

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

- Persisted scans: 4957; predictions: 48199; observations: 2995144.
- Matured sampled outcomes across 1/6/24/48h: 141768; gap abstentions: 48558. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50952051866 · **Generation:** 4957 · **Legacy run:** 50952051866
**Main quote time:** 2026-12-22T02:18:36.687065+00:00 · **Legacy report time:** 2026-12-22T02:19:12.968930+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15627 | 98.00 | +2.22% | 0.82x | STRONG 74/100 | HIGH 68/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.0974 | 75.51 | +0.77% | 15.93x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 41.88 | 72.04 | +0.14% | 5.19x | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | BCH/USD | 180.2 | 63.53 | -0.30% | 8.89x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | FET/USD ⭐ | 0.0802 | 48.77 | +0.12% | 2.91x | MODERATE 69/100 | VERY_HIGH 72/100 | Watch |
| 6 | SYRUP/USD | 0.06183 | 42.02 | -0.26% | 1.43x | WEAK 36/100 | VERY_HIGH 72/100 | Watch |
| 7 | PUMP/USD | 0.002602 | 39.22 | +0.19% | 1.43x | MODERATE 55/100 | HIGH 60/100 | Watch |
| 8 | DGAI/USD | 0.70704 | 33.82 | +0.08% | 0.92x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | OP/USD | 0.05877 | 24.11 | +0.09% | 0.28x | WEAK 27/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.0974 | 59.87 | +0.77% | 15.93x | 9941 | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 41.88 | 56.48 | +0.14% | 5.19x | 12468 | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | FET/USD ⭐ | 0.0802 | 51.24 | +0.12% | 2.91x | 4155 | STRONG 71/100 | VERY_HIGH 72/100 | Watch |
| 4 | CAP/USD | 0.095713 | 36.72 | +0.39% | 1.03x | 2898 | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** ALGO/USD, LTC/USD, FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
