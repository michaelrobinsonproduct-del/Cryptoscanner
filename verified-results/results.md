# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T23:20:57.165261+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51461338732
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9cfe9e94e7ceb6c7b9630f285434b3c8440f3781 (atomic ledger/results publication)
**Ledger generation:** 5208 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 32.035 | 84.475 | 88.582 | +8.37% | -0.11% | 0.64x | 8.4 | 2026-12-23T23:20:48.782102+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002781 | 75.518 | 78.417 | +5.86% | +0.65% | 0.38x | 7.2 | 2026-12-23T23:20:48.782102+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.16079 | 68.524 | 52.302 | +2.53% | +0.44% | 2.40x | 9.3 | 2026-12-23T23:20:48.782102+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TAO/USD | 167.939 | 66.800 | 54.276 | +0.37% | +0.36% | 2.07x | 6.7 | 2026-12-23T23:20:48.782102+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | VIRTUAL/USD | 0.3095 | 55.298 | 60.157 | +4.67% | +0.52% | 0.25x | 9.7 | 2026-12-23T23:20:48.782102+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | PAXG/USD | 3602.78 | 54.029 | 38.322 | +0.42% | +0.14% | 71.59x | 1.1 | 2026-12-23T23:20:48.782102+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1257 | 52.615 | 58.827 | +3.37% | +0.24% | 0.26x | 15.9 | 2026-12-23T23:20:48.782102+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2563 | 48.136 | 50.355 | +2.89% | +0.12% | 0.72x | 11.7 | 2026-12-23T23:20:48.782102+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | OCEAN/USD | 0.11345 | 36.886 | 33.249 | +0.42% | +0.10% | 1.32x | 1.8 | 2026-12-23T23:20:48.782102+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 10 | PIEVERSE/USD | 4.0385 | 34.971 | 37.056 | +1.28% | -0.26% | 0.92x | 9.9 | 2026-12-23T23:20:48.782102+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.284403 | 34.846 | 43.809 | +0.51% | -0.00% | 0.10x | 0.6 | 2026-12-23T23:20:48.782102+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 88.582 | 32.035 | -0.11% | 0.64x |
| 2 | PUMP/USD | 78.417 | 0.002781 | +0.65% | 0.38x |
| 3 | VIRTUAL/USD | 60.157 | 0.3095 | +0.52% | 0.25x |
| 4 | ENA/USD | 58.827 | 0.1257 | +0.24% | 0.26x |
| 5 | TAO/USD | 54.276 | 167.939 | +0.36% | 2.07x |
| 6 | ONDO/USD | 52.302 | 0.16079 | +0.44% | 2.40x |
| 7 | WLD/USD | 50.355 | 0.2563 | +0.12% | 0.72x |
| 8 | TRX/USD | 43.809 | 0.284403 | -0.00% | 0.10x |
| 9 | PAXG/USD | 38.322 | 3602.78 | +0.14% | 71.59x |
| 10 | PIEVERSE/USD | 37.056 | 4.0385 | -0.26% | 0.92x |
| 11 | OCEAN/USD | 33.249 | 0.11345 | +0.10% | 1.32x |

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

- Persisted scans: 5208; predictions: 50334; observations: 3145262.
- Matured sampled outcomes across 1/6/24/48h: 148452; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1073 (sampled only; not a success-rate estimate).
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

**Writer:** 51461338732 · **Generation:** 5208 · **Legacy run:** 51461338732
**Main quote time:** 2026-12-23T23:20:57.165261+00:00 · **Legacy report time:** 2026-12-23T23:21:52.355071+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 32.035 | 84.47 | -0.11% | 0.64x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 2 | PUMP/USD | 0.002781 | 75.52 | +0.65% | 0.38x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 3 | ONDO/USD ⭐ | 0.16079 | 68.52 | +0.44% | 2.40x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD ⭐ | 167.939 | 66.80 | +0.36% | 2.07x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 5 | VIRTUAL/USD | 0.3095 | 55.30 | +0.52% | 0.25x | MODERATE 58/100 | VERY_HIGH 75/100 | Watch |
| 6 | PAXG/USD | 3602.78 | 54.03 | +0.14% | 71.59x | STRONG 72/100 | HIGH 60/100 | Watch |
| 7 | ENA/USD | 0.1257 | 52.61 | +0.24% | 0.26x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 8 | WLD/USD | 0.2563 | 48.14 | +0.12% | 0.72x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 9 | OCEAN/USD | 0.11345 | 36.89 | +0.10% | 1.32x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 10 | PIEVERSE/USD | 4.0385 | 34.97 | -0.26% | 0.92x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | TRX/USD | 0.284403 | 34.85 | -0.00% | 0.10x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.16079 | 64.85 | +0.44% | 2.40x | 8815 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 167.5552 | 48.63 | +0.36% | 2.07x | 10164 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ONDO/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
