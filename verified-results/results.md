# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T15:46:30.290782+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49835556056
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c8f3754668b153599fcefa0197f376bedd076feb (atomic ledger/results publication)
**Ledger generation:** 4396 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8027 | 83.695 | 72.779 | +5.90% | -0.82% | 2.74x | 7.5 | 2026-12-16T15:46:21.884569+00:00 | Not calibrated | STRONG 72/100 | HIGH 66/100 | Watch | WATCH |
| 2 | TAO/USD | 147.6279 | 69.457 | 65.939 | +2.23% | +0.12% | 1.29x | 9.3 | 2026-12-16T15:46:21.884569+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZBCN/USD | 0.001453 | 66.797 | 59.605 | +4.23% | -1.56% | 3.61x | 6.9 | 2026-12-16T15:46:21.884569+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 4 | VVV/USD | 23.829 | 64.047 | 70.073 | +3.52% | -0.25% | 0.52x | 9.2 | 2026-12-16T15:46:21.884569+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | INJ/USD | 4.744 | 55.860 | 41.289 | +1.45% | +0.00% | 2.46x | 8.4 | 2026-12-16T15:46:21.884569+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 6 | SENT/USD | 0.0237 | 55.777 | 56.038 | +4.51% | -0.47% | 1.21x | 12.7 | 2026-12-16T15:46:21.884569+00:00 | Not calibrated | WEAK 33/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | PEPE/USD | 3.563e-06 | 55.743 | 63.783 | +3.07% | -0.11% | 0.25x | 5.6 | 2026-12-16T15:46:21.884569+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | MORPHO/USD | 1.31592 | 49.140 | 34.429 | +0.86% | -0.06% | 4.15x | 5.5 | 2026-12-16T15:46:21.884569+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | ENA/USD | 0.099 | 46.523 | 57.780 | +2.70% | -0.90% | 0.32x | 10.1 | 2026-12-16T15:46:21.884569+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | AVAX/USD | 5.527 | 46.033 | 42.336 | +0.67% | +0.00% | 1.37x | 5.4 | 2026-12-16T15:46:21.884569+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XMR/USD | 352.28 | 45.427 | 50.420 | +0.85% | -0.16% | 0.58x | 21.1 | 2026-12-16T15:46:21.884569+00:00 | Not calibrated | WEAK 18/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | BASED/USD | 0.05075 | 44.168 | 46.981 | +2.67% | -0.57% | 1.00x | 15.8 | 2026-12-16T15:46:21.884569+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 72.779 | 0.8027 | -0.82% | 2.74x |
| 2 | VVV/USD | 70.073 | 23.829 | -0.25% | 0.52x |
| 3 | TAO/USD | 65.939 | 147.6279 | +0.12% | 1.29x |
| 4 | PEPE/USD | 63.783 | 3.563e-06 | -0.11% | 0.25x |
| 5 | ZBCN/USD | 59.605 | 0.001453 | -1.56% | 3.61x |
| 6 | ENA/USD | 57.780 | 0.099 | -0.90% | 0.32x |
| 7 | SENT/USD | 56.038 | 0.0237 | -0.47% | 1.21x |
| 8 | XMR/USD | 50.420 | 352.28 | -0.16% | 0.58x |
| 9 | BASED/USD | 46.981 | 0.05075 | -0.57% | 1.00x |
| 10 | AVAX/USD | 42.336 | 5.527 | +0.00% | 1.37x |
| 11 | INJ/USD | 41.289 | 4.744 | +0.00% | 2.46x |
| 12 | MORPHO/USD | 34.429 | 1.31592 | -0.06% | 4.15x |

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

- Persisted scans: 4396; predictions: 42645; observations: 2657649.
- Matured sampled outcomes across 1/6/24/48h: 125417; gap abstentions: 40003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49835556056 · **Generation:** 4396 · **Legacy run:** 49835556056
**Main quote time:** 2026-12-16T15:46:30.290782+00:00 · **Legacy report time:** 2026-12-16T15:46:59.556418+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD | 0.8027 | 83.70 | -0.82% | 2.74x | STRONG 72/100 | HIGH 66/100 | Watch |
| 2 | TAO/USD ⭐ | 147.6279 | 69.46 | +0.12% | 1.29x | STRONG 70/100 | HIGH 55/100 | Watch |
| 3 | ZBCN/USD | 0.001453 | 66.80 | -1.56% | 3.61x | MODERATE 63/100 | VERY_HIGH 70/100 | Do nothing |
| 4 | VVV/USD | 23.829 | 64.05 | -0.25% | 0.52x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 5 | INJ/USD | 4.744 | 55.86 | +0.00% | 2.46x | STRONG 73/100 | HIGH 60/100 | Watch |
| 6 | SENT/USD | 0.0237 | 55.78 | -0.47% | 1.21x | WEAK 33/100 | EXTREME 86/100 | Do nothing |
| 7 | PEPE/USD | 3.563e-06 | 55.74 | -0.11% | 0.25x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | MORPHO/USD | 1.31592 | 49.14 | -0.06% | 4.15x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 9 | ENA/USD | 0.099 | 46.52 | -0.90% | 0.32x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | AVAX/USD | 5.527 | 46.03 | +0.00% | 1.37x | MODERATE 58/100 | HIGH 55/100 | Watch |
| 11 | XMR/USD | 352.28 | 45.43 | -0.16% | 0.58x | WEAK 18/100 | EXTREME 88/100 | Do nothing |
| 12 | BASED/USD | 0.05075 | 44.17 | -0.57% | 1.00x | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 147.6279 | 70.06 | +0.12% | 1.29x | 7389 | STRONG 70/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
