# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T16:17:33.669403+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52334437114
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 337ab52c3729747be36783013e813f6044f8590d (atomic ledger/results publication)
**Ledger generation:** 5687 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.686 | 74.684 | 82.555 | +4.66% | -0.20% | 0.31x | 7.4 | 2026-12-28T16:17:29.005617+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | GWEI/USD | 0.016793 | 57.086 | 30.892 | +1.68% | +2.24% | 8.87x | 24.4 | 2026-12-28T16:17:29.005617+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.439 | 54.446 | 62.066 | +8.11% | -0.47% | 0.47x | 31.3 | 2026-12-28T16:17:29.005617+00:00 | Not calibrated | WEAK 22/100 | EXTREME 93/100 | Do nothing | WATCH |
| 4 | MON/USD | 0.009 | 49.040 | 47.213 | +2.51% | +0.45% | 0.96x | 11.1 | 2026-12-28T16:17:29.005617+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | AKE/USD | 0.00036374 | 37.615 | 41.119 | +2.87% | -2.00% | 1.65x | 20.6 | 2026-12-28T16:17:29.005617+00:00 | Not calibrated | WEAK 29/100 | EXTREME 89/100 | Do nothing | WATCH |
| 6 | ALGO/USD | 0.10311 | 36.546 | 43.720 | +0.88% | -0.82% | 0.69x | 8.7 | 2026-12-28T16:17:29.005617+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | DGAI/USD | 0.71537 | 35.608 | 37.709 | +0.35% | -0.25% | 0.92x | 15.8 | 2026-12-28T16:17:29.005617+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | JTO/USD | 0.16475 | 32.939 | 37.964 | +1.85% | -0.08% | 0.54x | 11.5 | 2026-12-28T16:17:29.005617+00:00 | Not calibrated | WEAK 16/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.348 | 32.000 | 24.589 | +0.29% | +1.27% | 1.11x | 23.8 | 2026-12-28T16:17:29.005617+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | PIEVERSE/USD | 4.5535 | 22.369 | 25.620 | +0.73% | +0.08% | 0.64x | 21.8 | 2026-12-28T16:17:29.005617+00:00 | Not calibrated | WEAK 21/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 82.555 | 33.686 | -0.20% | 0.31x |
| 2 | RIVER/USD | 62.066 | 1.439 | -0.47% | 0.47x |
| 3 | MON/USD | 47.213 | 0.009 | +0.45% | 0.96x |
| 4 | ALGO/USD | 43.720 | 0.10311 | -0.82% | 0.69x |
| 5 | AKE/USD | 41.119 | 0.00036374 | -2.00% | 1.65x |
| 6 | JTO/USD | 37.964 | 0.16475 | -0.08% | 0.54x |
| 7 | DGAI/USD | 37.709 | 0.71537 | -0.25% | 0.92x |
| 8 | GWEI/USD | 30.892 | 0.016793 | +2.24% | 8.87x |
| 9 | PIEVERSE/USD | 25.620 | 4.5535 | +0.08% | 0.64x |
| 10 | PEARL/USD | 24.589 | 1.348 | +1.27% | 1.11x |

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

- Persisted scans: 5687; predictions: 54564; observations: 3434270.
- Matured sampled outcomes across 1/6/24/48h: 166485; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52334437114 · **Generation:** 5687 · **Legacy run:** 52334437114
**Main quote time:** 2026-12-28T16:17:33.669403+00:00 · **Legacy report time:** 2026-12-28T16:18:05.755800+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 33.686 | 74.68 | -0.20% | 0.31x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 2 | GWEI/USD ⭐ | 0.016793 | 57.09 | +2.24% | 8.87x | STRONG 84/100 | VERY_HIGH 79/100 | Watch |
| 3 | RIVER/USD | 1.439 | 54.45 | -0.47% | 0.47x | WEAK 22/100 | EXTREME 93/100 | Do nothing |
| 4 | MON/USD | 0.009 | 49.04 | +0.45% | 0.96x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 5 | AKE/USD | 0.00036374 | 37.62 | -2.00% | 1.65x | WEAK 29/100 | EXTREME 89/100 | Do nothing |
| 6 | ALGO/USD | 0.10311 | 36.55 | -0.82% | 0.69x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | DGAI/USD | 0.71537 | 35.61 | -0.25% | 0.92x | WEAK 18/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | JTO/USD | 0.16475 | 32.94 | -0.08% | 0.54x | WEAK 16/100 | EXTREME 94/100 | Do nothing |
| 9 | PEARL/USD ⭐ | 1.348 | 32.00 | +1.27% | 1.11x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 10 | PIEVERSE/USD | 4.5535 | 22.37 | +0.08% | 0.64x | WEAK 21/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BLESS/USD | 0.011869 | 46.41 | +1.72% | 3.33x | 1380 | MODERATE 63/100 | VERY_HIGH 82/100 | Watch |
| 2 | GWEI/USD ⭐ | 0.016793 | 44.13 | +2.24% | 8.87x | 1010 | STRONG 72/100 | EXTREME 89/100 | Do nothing |
| 3 | PEARL/USD ⭐ | 1.348 | 32.39 | +1.27% | 1.11x | 10767 | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** GWEI/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
