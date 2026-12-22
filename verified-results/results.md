# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T05:43:17.208113+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50982936148
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1698dbc565bd916102a3f5f299b4f546e2d09871 (atomic ledger/results publication)
**Ledger generation:** 4976 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3142 | 87.668 | 70.271 | +7.05% | +0.48% | 2.92x | 12.7 | 2026-12-22T05:43:10.681993+00:00 | Not calibrated | STRONG 94/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | CC/USD | 0.08206 | 59.651 | 48.054 | +2.24% | -0.68% | 5.88x | 7.3 | 2026-12-22T05:43:10.681993+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 3 | BCH/USD | 179.6 | 58.360 | 47.365 | +1.79% | -0.80% | 2.64x | 5.0 | 2026-12-22T05:43:10.681993+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.1518 | 54.509 | 68.602 | +2.79% | -1.33% | 0.26x | 11.9 | 2026-12-22T05:43:10.681993+00:00 | Not calibrated | WEAK 27/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | VVV/USD | 29.411 | 53.153 | 57.483 | +1.04% | -0.54% | 0.84x | 7.5 | 2026-12-22T05:43:10.681993+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | INJ/USD | 4.928 | 47.167 | 34.801 | +0.47% | -0.53% | 18.39x | 8.1 | 2026-12-22T05:43:10.681993+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 7 | MON/USD | 0.00747 | 46.823 | 30.480 | +0.54% | +0.27% | 5.00x | 13.4 | 2026-12-22T05:43:10.681993+00:00 | Not calibrated | STRONG 73/100 | HIGH 66/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.7293 | 43.619 | 50.865 | +3.52% | -1.70% | 1.13x | 34.6 | 2026-12-22T05:43:10.681993+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4406 | 41.037 | 45.415 | +1.51% | -0.36% | 0.74x | 0.7 | 2026-12-22T05:43:10.681993+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | DCR/USD | 7.42 | 33.619 | 37.145 | +1.64% | -0.04% | 0.67x | 12.1 | 2026-12-22T05:43:10.681993+00:00 | Not calibrated | WEAK 17/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | WLD/USD | 0.2407 | 30.026 | 33.961 | +0.67% | -0.42% | 0.81x | 12.5 | 2026-12-22T05:43:10.681993+00:00 | Not calibrated | WEAK 15/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 70.271 | 0.3142 | +0.48% | 2.92x |
| 2 | ONDO/USD | 68.602 | 0.1518 | -1.33% | 0.26x |
| 3 | VVV/USD | 57.483 | 29.411 | -0.54% | 0.84x |
| 4 | DGAI/USD | 50.865 | 0.7293 | -1.70% | 1.13x |
| 5 | CC/USD | 48.054 | 0.08206 | -0.68% | 5.88x |
| 6 | BCH/USD | 47.365 | 179.6 | -0.80% | 2.64x |
| 7 | PEARL/USD | 45.415 | 1.4406 | -0.36% | 0.74x |
| 8 | DCR/USD | 37.145 | 7.42 | -0.04% | 0.67x |
| 9 | INJ/USD | 34.801 | 4.928 | -0.53% | 18.39x |
| 10 | WLD/USD | 33.961 | 0.2407 | -0.42% | 0.81x |
| 11 | MON/USD | 30.480 | 0.00747 | +0.27% | 5.00x |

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

- Persisted scans: 4976; predictions: 48416; observations: 3006618.
- Matured sampled outcomes across 1/6/24/48h: 142108; gap abstentions: 48632. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50982936148 · **Generation:** 4976 · **Legacy run:** 50982936148
**Main quote time:** 2026-12-22T05:43:17.208113+00:00 · **Legacy report time:** 2026-12-22T05:44:06.574961+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3142 | 87.67 | +0.48% | 2.92x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | CC/USD | 0.08206 | 59.65 | -0.68% | 5.88x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 3 | BCH/USD | 179.6 | 58.36 | -0.80% | 2.64x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | ONDO/USD | 0.1518 | 54.51 | -1.33% | 0.26x | WEAK 27/100 | EXTREME 86/100 | Do nothing |
| 5 | VVV/USD | 29.411 | 53.15 | -0.54% | 0.84x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 6 | INJ/USD | 4.928 | 47.17 | -0.53% | 18.39x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 7 | MON/USD | 0.00747 | 46.82 | +0.27% | 5.00x | STRONG 73/100 | HIGH 66/100 | Watch |
| 8 | DGAI/USD | 0.7293 | 43.62 | -1.70% | 1.13x | WEAK 22/100 | VERY_HIGH 84/100 | Do nothing |
| 9 | PEARL/USD | 1.4406 | 41.04 | -0.36% | 0.74x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | DCR/USD | 7.42 | 33.62 | -0.04% | 0.67x | WEAK 17/100 | EXTREME 87/100 | Do nothing |
| 11 | WLD/USD | 0.2407 | 30.03 | -0.42% | 0.81x | WEAK 15/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3142 | 65.80 | +0.48% | 2.92x | 923 | STRONG 93/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** GRASS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
