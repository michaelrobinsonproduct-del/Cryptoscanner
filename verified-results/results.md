# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T17:37:43.702054+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53008648569
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4f14e73252508785fbc6cebc218b17f3e5f7bc91 (atomic ledger/results publication)
**Ledger generation:** 6072 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.55 | 83.474 | 90.038 | +5.11% | -0.26% | 0.47x | 1.4 | 2026-12-31T17:37:36.450633+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ZEC/USD | 1016.84 | 79.960 | 84.336 | +4.46% | -0.02% | 0.57x | 3.8 | 2026-12-31T17:37:36.450633+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | STRK/USD | 0.07614 | 73.513 | 74.649 | +3.47% | +0.31% | 0.73x | 9.2 | 2026-12-31T17:37:36.450633+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003602 | 71.845 | 69.901 | +3.45% | +0.28% | 1.06x | 11.1 | 2026-12-31T17:37:36.450633+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SOMI/USD | 0.1919 | 70.409 | 65.743 | +9.91% | +0.42% | 1.26x | 20.9 | 2026-12-31T17:37:36.450633+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | ACU/USD | 0.1108 | 66.645 | 67.459 | +5.42% | +0.81% | 0.51x | 9.0 | 2026-12-31T17:37:36.450633+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | ZAMA/USD | 0.0401 | 62.504 | 65.998 | +10.87% | +0.86% | 0.22x | 27.5 | 2026-12-31T17:37:36.450633+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.09887 | 61.469 | 61.528 | +1.58% | +0.26% | 0.86x | 9.1 | 2026-12-31T17:37:36.450633+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PAXG/USD | 3550.01 | 61.075 | 50.520 | +1.23% | +0.02% | 2.04x | 0.8 | 2026-12-31T17:37:36.450633+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ATOM/USD | 0.9465 | 50.340 | 48.122 | +3.35% | -0.48% | 1.46x | 15.9 | 2026-12-31T17:37:36.450633+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | POPCAT/USD | 0.02595 | 40.430 | 40.780 | +2.81% | -0.57% | 1.25x | 23.1 | 2026-12-31T17:37:36.450633+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 12 | GRASS/USD | 0.3374 | 31.735 | 39.905 | +2.24% | -0.79% | 0.58x | 20.8 | 2026-12-31T17:37:36.450633+00:00 | Not calibrated | WEAK 11/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 90.038 | 69.55 | -0.26% | 0.47x |
| 2 | ZEC/USD | 84.336 | 1016.84 | -0.02% | 0.57x |
| 3 | STRK/USD | 74.649 | 0.07614 | +0.31% | 0.73x |
| 4 | PUMP/USD | 69.901 | 0.003602 | +0.28% | 1.06x |
| 5 | ACU/USD | 67.459 | 0.1108 | +0.81% | 0.51x |
| 6 | ZAMA/USD | 65.998 | 0.0401 | +0.86% | 0.22x |
| 7 | SOMI/USD | 65.743 | 0.1919 | +0.42% | 1.26x |
| 8 | CC/USD | 61.528 | 0.09887 | +0.26% | 0.86x |
| 9 | PAXG/USD | 50.520 | 3550.01 | +0.02% | 2.04x |
| 10 | ATOM/USD | 48.122 | 0.9465 | -0.48% | 1.46x |
| 11 | POPCAT/USD | 40.780 | 0.02595 | -0.57% | 1.25x |
| 12 | GRASS/USD | 39.905 | 0.3374 | -0.79% | 0.58x |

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

- Persisted scans: 6072; predictions: 58883; observations: 3667105.
- Matured sampled outcomes across 1/6/24/48h: 181507; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1283 (sampled only; not a success-rate estimate).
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

**Writer:** 53008648569 · **Generation:** 6072 · **Legacy run:** 53008648569
**Main quote time:** 2026-12-31T17:37:43.702054+00:00 · **Legacy report time:** 2026-12-31T17:38:32.828293+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 69.55 | 83.47 | -0.26% | 0.47x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 2 | ZEC/USD | 1016.84 | 79.96 | -0.02% | 0.57x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 3 | STRK/USD | 0.07614 | 73.51 | +0.31% | 0.73x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.003602 | 71.84 | +0.28% | 1.06x | STRONG 76/100 | HIGH 68/100 | Watch |
| 5 | SOMI/USD ⭐ | 0.1919 | 70.41 | +0.42% | 1.26x | STRONG 70/100 | VERY_HIGH 79/100 | Watch |
| 6 | ACU/USD | 0.1108 | 66.65 | +0.81% | 0.51x | MODERATE 63/100 | VERY_HIGH 75/100 | Watch |
| 7 | ZAMA/USD | 0.0401 | 62.50 | +0.86% | 0.22x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 8 | CC/USD | 0.09887 | 61.47 | +0.26% | 0.86x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 9 | PAXG/USD | 3550.01 | 61.08 | +0.02% | 2.04x | STRONG 76/100 | HIGH 55/100 | Watch |
| 10 | ATOM/USD | 0.9465 | 50.34 | -0.48% | 1.46x | WEAK 40/100 | VERY_HIGH 72/100 | Watch |
| 11 | POPCAT/USD | 0.02595 | 40.43 | -0.57% | 1.25x | WEAK 20/100 | VERY_HIGH 78/100 | Do nothing |
| 12 | GRASS/USD | 0.3374 | 31.74 | -0.79% | 0.58x | WEAK 11/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003602 | 77.21 | +0.28% | 1.06x | 7872 | STRONG 79/100 | HIGH 68/100 | Watch |
| 2 | SOMI/USD ⭐ | 0.1914 | 59.62 | +0.42% | 1.26x | 1034 | MODERATE 65/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** PUMP/USD, SOMI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
