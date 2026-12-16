# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T21:40:27.316980+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49910496438
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 64e442c9cdf450db65923633d1d07479b92f3743 (atomic ledger/results publication)
**Ledger generation:** 4425 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.493 | 85.422 | 89.658 | +6.41% | +0.12% | 0.52x | 9.0 | 2026-12-16T21:40:20.984599+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | HYPE/USD | 62.46 | 72.456 | 59.052 | +0.69% | -0.32% | 2.75x | 1.6 | 2026-12-16T21:40:20.984599+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 628.29 | 69.000 | 65.899 | +1.83% | +0.03% | 1.29x | 3.8 | 2026-12-16T21:40:20.984599+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TAO/USD | 148.8427 | 68.561 | 72.944 | +3.07% | -0.01% | 0.57x | 7.1 | 2026-12-16T21:40:20.984599+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | FARTCOIN/USD | 0.06343 | 67.696 | 75.035 | +9.06% | -0.22% | 0.38x | 15.8 | 2026-12-16T21:40:20.984599+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | ENA/USD | 0.1002 | 66.952 | 67.584 | +3.94% | -0.30% | 1.09x | 10.0 | 2026-12-16T21:40:20.984599+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ZRO/USD | 0.638 | 64.341 | 69.861 | +5.80% | +0.16% | 0.37x | 15.7 | 2026-12-16T21:40:20.984599+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.588e-06 | 59.364 | 68.329 | +3.79% | -0.17% | 0.19x | 5.6 | 2026-12-16T21:40:20.984599+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.26 | 59.077 | 60.450 | +5.02% | +0.22% | 0.75x | 17.8 | 2026-12-16T21:40:20.984599+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | MORPHO/USD | 1.33244 | 58.930 | 44.038 | +2.12% | -0.02% | 9.75x | 4.9 | 2026-12-16T21:40:20.984599+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | RIVER/USD | 0.867 | 58.904 | 58.469 | +4.96% | +0.02% | 1.03x | 17.3 | 2026-12-16T21:40:20.984599+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | PENGU/USD | 0.003137 | 57.827 | 53.204 | +3.39% | +0.26% | 1.33x | 6.4 | 2026-12-16T21:40:20.984599+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 89.658 | 24.493 | +0.12% | 0.52x |
| 2 | FARTCOIN/USD | 75.035 | 0.06343 | -0.22% | 0.38x |
| 3 | TAO/USD | 72.944 | 148.8427 | -0.01% | 0.57x |
| 4 | ZRO/USD | 69.861 | 0.638 | +0.16% | 0.37x |
| 5 | PEPE/USD | 68.329 | 3.588e-06 | -0.17% | 0.19x |
| 6 | ENA/USD | 67.584 | 0.1002 | -0.30% | 1.09x |
| 7 | ZEC/USD | 65.899 | 628.29 | +0.03% | 1.29x |
| 8 | LIGHTER/USD | 60.450 | 2.26 | +0.22% | 0.75x |
| 9 | HYPE/USD | 59.052 | 62.46 | -0.32% | 2.75x |
| 10 | RIVER/USD | 58.469 | 0.867 | +0.02% | 1.03x |
| 11 | PENGU/USD | 53.204 | 0.003137 | +0.26% | 1.33x |
| 12 | MORPHO/USD | 44.038 | 1.33244 | -0.02% | 9.75x |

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

- Persisted scans: 4425; predictions: 42985; observations: 2675078.
- Matured sampled outcomes across 1/6/24/48h: 126535; gap abstentions: 40377. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49910496438 · **Generation:** 4425 · **Legacy run:** 49910496438
**Main quote time:** 2026-12-16T21:40:27.316980+00:00 · **Legacy report time:** 2026-12-16T21:41:04.660400+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.493 | 85.42 | +0.12% | 0.52x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 2 | HYPE/USD | 62.46 | 72.46 | -0.32% | 2.75x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 628.29 | 69.00 | +0.03% | 1.29x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD | 148.8427 | 68.56 | -0.01% | 0.57x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 5 | FARTCOIN/USD | 0.06343 | 67.70 | -0.22% | 0.38x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | ENA/USD | 0.1002 | 66.95 | -0.30% | 1.09x | WEAK 43/100 | HIGH 68/100 | Watch |
| 7 | ZRO/USD | 0.638 | 64.34 | +0.16% | 0.37x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 8 | PEPE/USD | 3.588e-06 | 59.36 | -0.17% | 0.19x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | LIGHTER/USD | 2.26 | 59.08 | +0.22% | 0.75x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 10 | MORPHO/USD | 1.33244 | 58.93 | -0.02% | 9.75x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 11 | RIVER/USD | 0.867 | 58.90 | +0.02% | 1.03x | MODERATE 49/100 | VERY_HIGH 73/100 | Watch |
| 12 | PENGU/USD | 0.003137 | 57.83 | +0.26% | 1.33x | STRONG 74/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD | 0.025928 | 75.60 | +0.52% | 2.24x | 2452 | STRONG 78/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
