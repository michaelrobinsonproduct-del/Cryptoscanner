# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T18:03:45.383740+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51129982411
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 90b2a593438b0096a12c6a8d7b566f9eeaaef216 (atomic ledger/results publication)
**Ledger generation:** 5050 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10494 | 82.328 | 91.892 | +8.87% | -0.59% | 0.34x | 16.2 | 2026-12-22T18:03:38.727398+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | CC/USD | 0.08564 | 76.167 | 84.749 | +6.70% | -0.06% | 0.17x | 5.8 | 2026-12-22T18:03:38.727398+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | DCR/USD | 7.455 | 57.969 | 41.827 | +2.12% | +0.23% | 4.66x | 8.0 | 2026-12-22T18:03:38.727398+00:00 | Not calibrated | STRONG 84/100 | HIGH 67/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.72522 | 55.261 | 57.161 | +2.94% | -0.39% | 1.00x | 13.5 | 2026-12-22T18:03:38.727398+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | ONDO/USD | 0.14878 | 48.713 | 55.171 | +0.74% | -0.24% | 0.47x | 10.1 | 2026-12-22T18:03:38.727398+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.097178 | 40.548 | 40.417 | +1.75% | -0.02% | 1.02x | 10.5 | 2026-12-22T18:03:38.727398+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | TRX/USD | 0.278327 | 39.775 | 49.680 | +0.32% | -0.03% | 0.02x | 0.6 | 2026-12-22T18:03:38.727398+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | FET/USD | 0.0792 | 34.800 | 29.463 | +0.25% | -0.25% | 1.66x | 12.6 | 2026-12-22T18:03:38.727398+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 9 | W/USD | 0.006186 | 24.947 | 30.312 | +1.05% | -0.50% | 0.71x | 16.2 | 2026-12-22T18:03:38.727398+00:00 | Not calibrated | WEAK 12/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.892 | 0.10494 | -0.59% | 0.34x |
| 2 | CC/USD | 84.749 | 0.08564 | -0.06% | 0.17x |
| 3 | DGAI/USD | 57.161 | 0.72522 | -0.39% | 1.00x |
| 4 | ONDO/USD | 55.171 | 0.14878 | -0.24% | 0.47x |
| 5 | TRX/USD | 49.680 | 0.278327 | -0.03% | 0.02x |
| 6 | DCR/USD | 41.827 | 7.455 | +0.23% | 4.66x |
| 7 | CAP/USD | 40.417 | 0.097178 | -0.02% | 1.02x |
| 8 | W/USD | 30.312 | 0.006186 | -0.50% | 0.71x |
| 9 | FET/USD | 29.463 | 0.0792 | -0.25% | 1.66x |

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

- Persisted scans: 5050; predictions: 49228; observations: 3050497.
- Matured sampled outcomes across 1/6/24/48h: 143919; gap abstentions: 49109. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1004 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51129982411 · **Generation:** 5050 · **Legacy run:** 51129982411
**Main quote time:** 2026-12-22T18:03:45.383740+00:00 · **Legacy report time:** 2026-12-22T18:04:39.385014+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10494 | 82.33 | -0.59% | 0.34x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 2 | CC/USD | 0.08564 | 76.17 | -0.06% | 0.17x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 3 | DCR/USD ⭐ | 7.455 | 57.97 | +0.23% | 4.66x | STRONG 94/100 | HIGH 67/100 | Consider small entry |
| 4 | DGAI/USD | 0.72522 | 55.26 | -0.39% | 1.00x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |
| 5 | ONDO/USD | 0.14878 | 48.71 | -0.24% | 0.47x | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | CAP/USD | 0.097178 | 40.55 | -0.02% | 1.02x | WEAK 25/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | TRX/USD | 0.278327 | 39.78 | -0.03% | 0.02x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | FET/USD | 0.0792 | 34.80 | -0.25% | 1.66x | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing |
| 9 | W/USD | 0.006186 | 24.95 | -0.50% | 0.71x | WEAK 12/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DCR/USD ⭐ | 7.453 | 58.00 | +0.23% | 4.66x | 2967 | STRONG 94/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
