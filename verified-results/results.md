# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T19:00:09.047798+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49365938101
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e95c365978a1f99af2b8840aa2deaca1c882c1ed (atomic ledger/results publication)
**Ledger generation:** 4146 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BAT/USD | 0.05992 | 79.813 | 64.144 | +5.44% | +0.13% | 4.31x | 11.7 | 2026-12-14T18:59:59.765441+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Watch | WATCH |
| 2 | SAPIEN/USD | 0.03921 | 76.603 | 70.673 | +9.01% | -0.33% | 1.76x | 12.8 | 2026-12-14T18:59:59.765441+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | LTC/USD | 40.6 | 74.970 | 60.216 | +1.45% | -0.05% | 11.46x | 4.9 | 2026-12-14T18:59:59.765441+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04189 | 73.090 | 76.551 | +9.06% | -0.86% | 1.09x | 19.1 | 2026-12-14T18:59:59.765441+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.7725 | 69.128 | 64.437 | +5.43% | +0.78% | 1.08x | 14.3 | 2026-12-14T18:59:59.765441+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | HYPE/USD | 62.09 | 57.378 | 61.485 | +1.04% | -0.31% | 0.74x | 1.6 | 2026-12-14T18:59:59.765441+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ARB/USD | 0.1009 | 53.886 | 41.352 | +2.23% | -0.49% | 11.26x | 19.9 | 2026-12-14T18:59:59.765441+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | TAO/USD | 149.4653 | 47.940 | 57.130 | +0.80% | -0.10% | 0.13x | 7.0 | 2026-12-14T18:59:59.765441+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.277853 | 41.488 | 41.721 | +0.60% | -0.09% | 1.02x | 0.0 | 2026-12-14T18:59:59.765441+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | ENA/USD | 0.1012 | 37.589 | 39.137 | +0.50% | -0.98% | 1.33x | 9.9 | 2026-12-14T18:59:59.765441+00:00 | Not calibrated | WEAK 39/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ZRO/USD | 0.646 | 33.730 | 35.730 | +1.73% | +0.31% | 0.64x | 15.6 | 2026-12-14T18:59:59.765441+00:00 | Not calibrated | WEAK 42/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | ATOM/USD | 0.9792 | 15.334 | 26.569 | +0.31% | -0.34% | 0.04x | 13.3 | 2026-12-14T18:59:59.765441+00:00 | Not calibrated | WEAK 8/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 76.551 | 0.04189 | -0.86% | 1.09x |
| 2 | SAPIEN/USD | 70.673 | 0.03921 | -0.33% | 1.76x |
| 3 | TRUMP/USD | 64.437 | 0.7725 | +0.78% | 1.08x |
| 4 | BAT/USD | 64.144 | 0.05992 | +0.13% | 4.31x |
| 5 | HYPE/USD | 61.485 | 62.09 | -0.31% | 0.74x |
| 6 | LTC/USD | 60.216 | 40.6 | -0.05% | 11.46x |
| 7 | TAO/USD | 57.130 | 149.4653 | -0.10% | 0.13x |
| 8 | TRX/USD | 41.721 | 0.277853 | -0.09% | 1.02x |
| 9 | ARB/USD | 41.352 | 0.1009 | -0.49% | 11.26x |
| 10 | ENA/USD | 39.137 | 0.1012 | -0.98% | 1.33x |
| 11 | ZRO/USD | 35.730 | 0.646 | +0.31% | 0.64x |
| 12 | ATOM/USD | 26.569 | 0.9792 | -0.34% | 0.04x |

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

- Persisted scans: 4146; predictions: 39920; observations: 2508244.
- Matured sampled outcomes across 1/6/24/48h: 118589; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49365938101 · **Generation:** 4146 · **Legacy run:** 49365938101
**Main quote time:** 2026-12-14T19:00:09.047798+00:00 · **Legacy report time:** 2026-12-14T19:00:31.178210+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BAT/USD ⭐ | 0.05992 | 79.81 | +0.13% | 4.31x | STRONG 90/100 | HIGH 66/100 | Watch |
| 2 | SAPIEN/USD | 0.03921 | 76.60 | -0.33% | 1.76x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 3 | LTC/USD | 40.6 | 74.97 | -0.05% | 11.46x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | STRK/USD | 0.04189 | 73.09 | -0.86% | 1.09x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 5 | TRUMP/USD ⭐ | 0.7725 | 69.13 | +0.78% | 1.08x | STRONG 75/100 | VERY_HIGH 73/100 | Watch |
| 6 | HYPE/USD | 62.09 | 57.38 | -0.31% | 0.74x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ARB/USD | 0.1009 | 53.89 | -0.49% | 11.26x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 8 | TAO/USD | 149.4653 | 47.94 | -0.10% | 0.13x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TRX/USD | 0.277853 | 41.49 | -0.09% | 1.02x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 10 | ENA/USD | 0.1012 | 37.59 | -0.98% | 1.33x | WEAK 39/100 | HIGH 61/100 | Watch |
| 11 | ZRO/USD | 0.646 | 33.73 | +0.31% | 0.64x | WEAK 42/100 | EXTREME 88/100 | Do nothing |
| 12 | ATOM/USD | 0.9792 | 15.33 | -0.34% | 0.04x | WEAK 8/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7685 | 75.07 | +0.61% | 1.27x | 3327 | STRONG 78/100 | HIGH 66/100 | Watch |
| 2 | BAT/USD ⭐ | 0.05992 | 74.47 | +0.13% | 4.31x | 2029 | STRONG 87/100 | HIGH 66/100 | Watch |

**Same-run overlap:** BAT/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
