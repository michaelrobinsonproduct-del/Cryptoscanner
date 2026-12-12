# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T22:05:51.869778+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49031581770
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bffa266a756d21732afc7caf3406a0b649c2e2fe (atomic ledger/results publication)
**Ledger generation:** 3942 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.82582 | 76.121 | 70.668 | +7.53% | +0.71% | 1.19x | 37.2 | 2026-12-12T22:05:43.024965+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | LTC/USD | 39.77 | 70.870 | 73.840 | +2.87% | -0.45% | 0.93x | 2.5 | 2026-12-12T22:05:43.024965+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XBT/USD | 47992.7 | 70.082 | 70.799 | +2.26% | +0.00% | 0.93x | 0.0 | 2026-12-12T22:05:43.024965+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ETH/USD | 1467.23 | 66.824 | 63.870 | +1.27% | -0.02% | 1.31x | 0.1 | 2026-12-12T22:05:43.024965+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78167 | 65.779 | 61.727 | +0.98% | -0.07% | 1.44x | 0.3 | 2026-12-12T22:05:43.024965+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | QNT/USD | 126.03 | 64.289 | 83.994 | +10.68% | -3.57% | 0.82x | 12.7 | 2026-12-12T22:05:43.024965+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 7 | MON/USD | 0.00725 | 62.964 | 72.023 | +11.54% | -1.64% | 0.91x | 27.7 | 2026-12-12T22:05:43.024965+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 8 | TNSR/USD | 0.01593 | 62.369 | 66.511 | +7.71% | +0.32% | 0.43x | 18.8 | 2026-12-12T22:05:43.024965+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | SUI/USD | 0.5808 | 59.738 | 46.197 | +0.62% | -0.29% | 6.74x | 1.7 | 2026-12-12T22:05:43.024965+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 10 | BNB/USD | 452.12 | 59.441 | 44.453 | +1.48% | -0.00% | 4.13x | 1.3 | 2026-12-12T22:05:43.024965+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 11 | ZEC/USD | 724.39 | 58.725 | 60.549 | +1.04% | -0.16% | 0.90x | 3.5 | 2026-12-12T22:05:43.024965+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | SOL/USD | 57.58 | 55.411 | 56.806 | +0.51% | -0.05% | 0.89x | 3.5 | 2026-12-12T22:05:43.024965+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 83.994 | 126.03 | -3.57% | 0.82x |
| 2 | LTC/USD | 73.840 | 39.77 | -0.45% | 0.93x |
| 3 | MON/USD | 72.023 | 0.00725 | -1.64% | 0.91x |
| 4 | XBT/USD | 70.799 | 47992.7 | +0.00% | 0.93x |
| 5 | DGAI/USD | 70.668 | 0.82582 | +0.71% | 1.19x |
| 6 | TNSR/USD | 66.511 | 0.01593 | +0.32% | 0.43x |
| 7 | ETH/USD | 63.870 | 1467.23 | -0.02% | 1.31x |
| 8 | XRP/USD | 61.727 | 0.78167 | -0.07% | 1.44x |
| 9 | ZEC/USD | 60.549 | 724.39 | -0.16% | 0.90x |
| 10 | SOL/USD | 56.806 | 57.58 | -0.05% | 0.89x |
| 11 | SUI/USD | 46.197 | 0.5808 | -0.29% | 6.74x |
| 12 | BNB/USD | 44.453 | 452.12 | -0.00% | 4.13x |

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

- Persisted scans: 3942; predictions: 37541; observations: 2385440.
- Matured sampled outcomes across 1/6/24/48h: 109306; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 875 (sampled only; not a success-rate estimate).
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

**Writer:** 49031581770 · **Generation:** 3942 · **Legacy run:** 49031581770
**Main quote time:** 2026-12-12T22:05:51.869778+00:00 · **Legacy report time:** 2026-12-12T22:06:31.354579+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.82582 | 76.12 | +0.71% | 1.19x | MODERATE 68/100 | VERY_HIGH 74/100 | Watch |
| 2 | LTC/USD | 39.77 | 70.87 | -0.45% | 0.93x | WEAK 40/100 | HIGH 68/100 | Watch |
| 3 | XBT/USD | 47992.7 | 70.08 | +0.00% | 0.93x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 4 | ETH/USD | 1467.23 | 66.82 | -0.02% | 1.31x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.78167 | 65.78 | -0.07% | 1.44x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | QNT/USD | 126.03 | 64.29 | -3.57% | 0.82x | WEAK 32/100 | VERY_HIGH 78/100 | Do nothing |
| 7 | MON/USD | 0.00725 | 62.96 | -1.64% | 0.91x | WEAK 26/100 | VERY_HIGH 84/100 | Do nothing |
| 8 | TNSR/USD | 0.01593 | 62.37 | +0.32% | 0.43x | MODERATE 56/100 | EXTREME 88/100 | Do nothing |
| 9 | SUI/USD | 0.5808 | 59.74 | -0.29% | 6.74x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 10 | BNB/USD | 452.12 | 59.44 | -0.00% | 4.13x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 11 | ZEC/USD | 724.39 | 58.73 | -0.16% | 0.90x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 12 | SOL/USD | 57.58 | 55.41 | -0.05% | 0.89x | WEAK 33/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.82624 | 81.47 | +0.71% | 1.19x | 37280 | STRONG 81/100 | HIGH 68/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
