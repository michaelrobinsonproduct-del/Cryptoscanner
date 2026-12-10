# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T18:49:10.848671+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48619785904
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9fe06ec766b302b886769a81a4b03082ae14d541 (atomic ledger/results publication)
**Ledger generation:** 3708 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XPL/USD | 0.02541 | 80.887 | 53.907 | +3.42% | +3.19% | 2.10x | 7.8 | 2026-12-10T18:49:02.066121+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | CAP/USD | 0.09844 | 72.728 | 79.411 | +5.70% | -0.18% | 0.42x | 6.1 | 2026-12-10T18:49:02.066121+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09711 | 64.283 | 64.379 | +3.23% | +0.63% | 0.67x | 12.4 | 2026-12-10T18:49:02.066121+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | STRK/USD | 0.0445 | 61.382 | 65.042 | +3.30% | +0.20% | 0.53x | 2.2 | 2026-12-10T18:49:02.066121+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | FET/USD | 0.0895 | 54.315 | 52.532 | +2.99% | +0.33% | 1.01x | 22.4 | 2026-12-10T18:49:02.066121+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | AZTEC/USD | 0.008951 | 46.873 | 41.059 | +2.60% | +0.03% | 1.56x | 15.7 | 2026-12-10T18:49:02.066121+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | GRASS/USD | 0.295 | 44.926 | 53.888 | +4.17% | -0.10% | 0.15x | 20.3 | 2026-12-10T18:49:02.066121+00:00 | Not calibrated | WEAK 17/100 | EXTREME 93/100 | Do nothing | WATCH |
| 8 | JTO/USD | 0.15926 | 42.959 | 49.193 | +3.68% | -0.31% | 0.53x | 15.1 | 2026-12-10T18:49:02.066121+00:00 | Not calibrated | WEAK 21/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | SENT/USD | 0.023963 | 29.884 | 29.963 | +0.49% | -0.19% | 1.09x | 8.3 | 2026-12-10T18:49:02.066121+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | DGAI/USD | 0.7687 | 27.396 | 26.959 | +0.54% | -0.15% | 1.12x | 42.1 | 2026-12-10T18:49:02.066121+00:00 | Not calibrated | WEAK 9/100 | EXTREME 90/100 | Do nothing | WATCH |
| 11 | TRUST/USD | 0.07743 | 25.551 | 32.434 | +0.69% | -1.09% | 0.86x | 16.8 | 2026-12-10T18:49:02.066121+00:00 | Not calibrated | WEAK 13/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 12 | MORPHO/USD | 1.2991 | 24.158 | 34.602 | +1.28% | -0.47% | 0.19x | 11.7 | 2026-12-10T18:49:02.066121+00:00 | Not calibrated | WEAK 12/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 79.411 | 0.09844 | -0.18% | 0.42x |
| 2 | STRK/USD | 65.042 | 0.0445 | +0.20% | 0.53x |
| 3 | ALGO/USD | 64.379 | 0.09711 | +0.63% | 0.67x |
| 4 | XPL/USD | 53.907 | 0.02541 | +3.19% | 2.10x |
| 5 | GRASS/USD | 53.888 | 0.295 | -0.10% | 0.15x |
| 6 | FET/USD | 52.532 | 0.0895 | +0.33% | 1.01x |
| 7 | JTO/USD | 49.193 | 0.15926 | -0.31% | 0.53x |
| 8 | AZTEC/USD | 41.059 | 0.008951 | +0.03% | 1.56x |
| 9 | MORPHO/USD | 34.602 | 1.2991 | -0.47% | 0.19x |
| 10 | TRUST/USD | 32.434 | 0.07743 | -1.09% | 0.86x |
| 11 | SENT/USD | 29.963 | 0.023963 | -0.19% | 1.09x |
| 12 | DGAI/USD | 26.959 | 0.7687 | -0.15% | 1.12x |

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

- Persisted scans: 3708; predictions: 34881; observations: 2245401.
- Matured sampled outcomes across 1/6/24/48h: 98414; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 651 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48619785904 · **Generation:** 3708 · **Legacy run:** 48619785904
**Main quote time:** 2026-12-10T18:49:10.848671+00:00 · **Legacy report time:** 2026-12-10T18:49:43.619757+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.02541 | 80.89 | +3.19% | 2.10x | STRONG 100/100 | VERY_HIGH 70/100 | Watch |
| 2 | CAP/USD | 0.09844 | 72.73 | -0.18% | 0.42x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 3 | ALGO/USD | 0.09711 | 64.28 | +0.63% | 0.67x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 4 | STRK/USD | 0.0445 | 61.38 | +0.20% | 0.53x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 5 | FET/USD ⭐ | 0.0895 | 54.31 | +0.33% | 1.01x | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |
| 6 | AZTEC/USD | 0.008951 | 46.87 | +0.03% | 1.56x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 7 | GRASS/USD | 0.295 | 44.93 | -0.10% | 0.15x | WEAK 17/100 | EXTREME 93/100 | Do nothing |
| 8 | JTO/USD | 0.15926 | 42.96 | -0.31% | 0.53x | WEAK 21/100 | EXTREME 94/100 | Do nothing |
| 9 | SENT/USD | 0.023963 | 29.88 | -0.19% | 1.09x | WEAK 25/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | DGAI/USD | 0.7687 | 27.40 | -0.15% | 1.12x | WEAK 9/100 | EXTREME 90/100 | Do nothing |
| 11 | TRUST/USD | 0.07743 | 25.55 | -1.09% | 0.86x | WEAK 13/100 | VERY_HIGH 83/100 | Do nothing |
| 12 | MORPHO/USD | 1.2991 | 24.16 | -0.47% | 0.19x | WEAK 12/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.02566 | 84.77 | +3.19% | 2.10x | 5180 | STRONG 100/100 | VERY_HIGH 76/100 | Watch |
| 2 | FET/USD ⭐ | 0.0895 | 66.61 | +0.33% | 1.01x | 6779 | MODERATE 68/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** XPL/USD, FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
