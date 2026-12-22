# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T18:23:26.134448+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51134371039
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e6d085f3fcacc205043a191a7dc1f24342d294e0 (atomic ledger/results publication)
**Ledger generation:** 5052 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10508 | 85.325 | 90.460 | +9.02% | -0.10% | 0.54x | 19.1 | 2026-12-22T18:23:19.936403+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | CC/USD | 0.08444 | 73.776 | 74.956 | +5.21% | -0.25% | 1.00x | 8.3 | 2026-12-22T18:23:19.936403+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.14941 | 61.659 | 57.845 | +1.17% | -0.60% | 1.68x | 10.7 | 2026-12-22T18:23:19.936403+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.71879 | 41.859 | 44.480 | +2.03% | -0.65% | 1.06x | 25.9 | 2026-12-22T18:23:19.936403+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | OP/USD | 0.0597 | 40.985 | 42.420 | +2.23% | -0.27% | 0.99x | 8.4 | 2026-12-22T18:23:19.936403+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | TRX/USD | 0.278315 | 40.664 | 49.429 | +0.31% | -0.02% | 0.13x | 1.0 | 2026-12-22T18:23:19.936403+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | W/USD | 0.006224 | 34.926 | 32.334 | +1.67% | +0.63% | 0.94x | 20.8 | 2026-12-22T18:23:19.936403+00:00 | Not calibrated | WEAK 37/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | DCR/USD | 7.459 | 33.512 | 38.851 | +2.18% | +0.09% | 0.42x | 14.8 | 2026-12-22T18:23:19.936403+00:00 | Not calibrated | WEAK 32/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | STRK/USD | 0.04894 | 29.450 | 32.055 | +0.51% | -0.08% | 0.78x | 18.4 | 2026-12-22T18:23:19.936403+00:00 | Not calibrated | WEAK 15/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | CAP/USD | 0.096675 | 28.358 | 38.896 | +1.22% | -0.51% | 0.20x | 6.1 | 2026-12-22T18:23:19.936403+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | FET/USD | 0.0793 | 17.503 | 24.056 | +0.38% | -0.25% | 0.47x | 25.2 | 2026-12-22T18:23:19.936403+00:00 | Not calibrated | WEAK 4/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 90.460 | 0.10508 | -0.10% | 0.54x |
| 2 | CC/USD | 74.956 | 0.08444 | -0.25% | 1.00x |
| 3 | ONDO/USD | 57.845 | 0.14941 | -0.60% | 1.68x |
| 4 | TRX/USD | 49.429 | 0.278315 | -0.02% | 0.13x |
| 5 | DGAI/USD | 44.480 | 0.71879 | -0.65% | 1.06x |
| 6 | OP/USD | 42.420 | 0.0597 | -0.27% | 0.99x |
| 7 | CAP/USD | 38.896 | 0.096675 | -0.51% | 0.20x |
| 8 | DCR/USD | 38.851 | 7.459 | +0.09% | 0.42x |
| 9 | W/USD | 32.334 | 0.006224 | +0.63% | 0.94x |
| 10 | STRK/USD | 32.055 | 0.04894 | -0.08% | 0.78x |
| 11 | FET/USD | 24.056 | 0.0793 | -0.25% | 0.47x |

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

- Persisted scans: 5052; predictions: 49249; observations: 3051685.
- Matured sampled outcomes across 1/6/24/48h: 143961; gap abstentions: 49119. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1004 (sampled only; not a success-rate estimate).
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

**Writer:** 51134371039 · **Generation:** 5052 · **Legacy run:** 51134371039
**Main quote time:** 2026-12-22T18:23:26.134448+00:00 · **Legacy report time:** 2026-12-22T18:24:04.365819+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10508 | 85.32 | -0.10% | 0.54x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 2 | CC/USD | 0.08444 | 73.78 | -0.25% | 1.00x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 3 | ONDO/USD | 0.14941 | 61.66 | -0.60% | 1.68x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 4 | DGAI/USD | 0.71879 | 41.86 | -0.65% | 1.06x | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | OP/USD | 0.0597 | 40.99 | -0.27% | 0.99x | WEAK 25/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | TRX/USD | 0.278315 | 40.66 | -0.02% | 0.13x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | W/USD | 0.006224 | 34.93 | +0.63% | 0.94x | WEAK 37/100 | EXTREME 86/100 | Do nothing |
| 8 | DCR/USD | 7.459 | 33.51 | +0.09% | 0.42x | WEAK 32/100 | EXTREME 88/100 | Do nothing |
| 9 | STRK/USD | 0.04894 | 29.45 | -0.08% | 0.78x | WEAK 15/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | CAP/USD | 0.096675 | 28.36 | -0.51% | 0.20x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | FET/USD | 0.0793 | 17.50 | -0.25% | 0.47x | WEAK 4/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
