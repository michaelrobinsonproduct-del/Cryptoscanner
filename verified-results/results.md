# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T10:02:26.808402+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50610129914
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0ebe2e416bc76fac665f5435597b02e48dad77c7 (atomic ledger/results publication)
**Ledger generation:** 4771 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.109 | 79.900 | 68.235 | +4.33% | -0.06% | 2.20x | 7.3 | 2026-12-20T10:02:20.952722+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PROS/USD | 0.6297 | 68.360 | 59.657 | +4.88% | +0.66% | 1.54x | 12.7 | 2026-12-20T10:02:20.952722+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 3 | INIT/USD | 0.3011 | 64.261 | 66.918 | +11.27% | +1.22% | 0.13x | 23.4 | 2026-12-20T10:02:20.952722+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | EIGEN/USD | 0.0881 | 63.025 | 50.837 | +4.26% | -0.56% | 11.43x | 22.8 | 2026-12-20T10:02:20.952722+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 5 | VVV/USD | 29.321 | 52.459 | 63.966 | +2.61% | -0.44% | 0.07x | 8.5 | 2026-12-20T10:02:20.952722+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | PEARL/USD | 1.4744 | 44.402 | 38.166 | +0.81% | +0.07% | 1.59x | 7.5 | 2026-12-20T10:02:20.952722+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03925 | 40.945 | 41.948 | +0.62% | +0.05% | 0.87x | 2.5 | 2026-12-20T10:02:20.952722+00:00 | Not calibrated | WEAK 40/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1575 | 39.842 | 41.598 | +2.41% | +0.71% | 0.47x | 12.7 | 2026-12-20T10:02:20.952722+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | RIVER/USD | 1.2543 | 37.693 | 53.051 | +4.73% | -4.43% | 1.68x | 25.5 | 2026-12-20T10:02:20.952722+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | MORPHO/USD | 1.76944 | 36.385 | 48.274 | +3.14% | -1.89% | 0.76x | 11.5 | 2026-12-20T10:02:20.952722+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 11 | AR/USD | 2.152 | 13.368 | 24.784 | +0.47% | -0.51% | 0.11x | 18.6 | 2026-12-20T10:02:20.952722+00:00 | Not calibrated | WEAK 7/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 68.235 | 0.109 | -0.06% | 2.20x |
| 2 | INIT/USD | 66.918 | 0.3011 | +1.22% | 0.13x |
| 3 | VVV/USD | 63.966 | 29.321 | -0.44% | 0.07x |
| 4 | PROS/USD | 59.657 | 0.6297 | +0.66% | 1.54x |
| 5 | RIVER/USD | 53.051 | 1.2543 | -4.43% | 1.68x |
| 6 | EIGEN/USD | 50.837 | 0.0881 | -0.56% | 11.43x |
| 7 | MORPHO/USD | 48.274 | 1.76944 | -1.89% | 0.76x |
| 8 | NIGHT/USD | 41.948 | 0.03925 | +0.05% | 0.87x |
| 9 | PONS/USD | 41.598 | 0.1575 | +0.71% | 0.47x |
| 10 | PEARL/USD | 38.166 | 1.4744 | +0.07% | 1.59x |
| 11 | AR/USD | 24.784 | 2.152 | -0.51% | 0.11x |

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

- Persisted scans: 4771; predictions: 46913; observations: 2882859.
- Matured sampled outcomes across 1/6/24/48h: 138566; gap abstentions: 45599. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50610129914 · **Generation:** 4771 · **Legacy run:** 50610129914
**Main quote time:** 2026-12-20T10:02:26.808402+00:00 · **Legacy report time:** 2026-12-20T10:03:07.646765+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.109 | 79.90 | -0.06% | 2.20x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | PROS/USD ⭐ | 0.6297 | 68.36 | +0.66% | 1.54x | STRONG 84/100 | HIGH 66/100 | Consider small entry |
| 3 | INIT/USD | 0.3011 | 64.26 | +1.22% | 0.13x | MODERATE 52/100 | EXTREME 87/100 | Do nothing |
| 4 | EIGEN/USD | 0.0881 | 63.02 | -0.56% | 11.43x | MODERATE 52/100 | VERY_HIGH 78/100 | Watch |
| 5 | VVV/USD | 29.321 | 52.46 | -0.44% | 0.07x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | PEARL/USD | 1.4744 | 44.40 | +0.07% | 1.59x | MODERATE 57/100 | HIGH 60/100 | Watch |
| 7 | NIGHT/USD | 0.03925 | 40.95 | +0.05% | 0.87x | WEAK 40/100 | HIGH 62/100 | Watch |
| 8 | PONS/USD | 0.1575 | 39.84 | +0.71% | 0.47x | MODERATE 45/100 | EXTREME 88/100 | Do nothing |
| 9 | RIVER/USD | 1.2543 | 37.69 | -4.43% | 1.68x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | MORPHO/USD | 1.76944 | 36.39 | -1.89% | 0.76x | WEAK 18/100 | VERY_HIGH 83/100 | Do nothing |
| 11 | AR/USD | 2.152 | 13.37 | -0.51% | 0.11x | WEAK 7/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PROS/USD ⭐ | 0.6296 | 75.25 | +0.66% | 1.54x | 4284 | STRONG 78/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PROS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
