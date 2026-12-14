# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T18:25:41.618758+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49358758284
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2609e0fd57973ca89439f86ef3666a6cde4842af (atomic ledger/results publication)
**Ledger generation:** 4143 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04255 | 110.196 | 76.827 | +10.78% | +3.67% | 10.57x | 16.5 | 2026-12-14T18:25:34.180025+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | MON/USD | 0.00739 | 62.044 | 72.079 | +9.32% | -0.67% | 0.33x | 27.1 | 2026-12-14T18:25:34.180025+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 3 | SAPIEN/USD | 0.03914 | 60.009 | 71.945 | +8.81% | -0.86% | 0.24x | 10.2 | 2026-12-14T18:25:34.180025+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | ENA/USD | 0.1019 | 59.957 | 44.464 | +1.19% | +0.10% | 2.50x | 9.8 | 2026-12-14T18:25:34.180025+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ARB/USD | 0.1007 | 59.873 | 44.375 | +2.03% | +0.10% | 12.58x | 9.9 | 2026-12-14T18:25:34.180025+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 6 | TAO/USD | 149.7518 | 57.508 | 59.019 | +1.00% | +0.26% | 0.72x | 5.9 | 2026-12-14T18:25:34.180025+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HYPE/USD | 62.17 | 56.057 | 61.593 | +1.17% | -0.13% | 0.51x | 3.2 | 2026-12-14T18:25:34.180025+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TRUMP/USD | 0.7657 | 55.290 | 58.545 | +4.50% | -0.26% | 0.80x | 13.1 | 2026-12-14T18:25:34.180025+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.278098 | 37.521 | 41.681 | +0.69% | +0.05% | 0.56x | 1.2 | 2026-12-14T18:25:34.180025+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.002427 | 29.041 | 34.561 | +0.41% | -0.08% | 0.49x | 8.2 | 2026-12-14T18:25:34.180025+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 76.827 | 0.04255 | +3.67% | 10.57x |
| 2 | MON/USD | 72.079 | 0.00739 | -0.67% | 0.33x |
| 3 | SAPIEN/USD | 71.945 | 0.03914 | -0.86% | 0.24x |
| 4 | HYPE/USD | 61.593 | 62.17 | -0.13% | 0.51x |
| 5 | TAO/USD | 59.019 | 149.7518 | +0.26% | 0.72x |
| 6 | TRUMP/USD | 58.545 | 0.7657 | -0.26% | 0.80x |
| 7 | ENA/USD | 44.464 | 0.1019 | +0.10% | 2.50x |
| 8 | ARB/USD | 44.375 | 0.1007 | +0.10% | 12.58x |
| 9 | TRX/USD | 41.681 | 0.278098 | +0.05% | 0.56x |
| 10 | PUMP/USD | 34.561 | 0.002427 | -0.08% | 0.49x |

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

- Persisted scans: 4143; predictions: 39884; observations: 2506441.
- Matured sampled outcomes across 1/6/24/48h: 118448; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49358758284 · **Generation:** 4143 · **Legacy run:** 49358758284
**Main quote time:** 2026-12-14T18:25:41.618758+00:00 · **Legacy report time:** 2026-12-14T18:26:05.551268+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04255 | 110.20 | +3.67% | 10.57x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | MON/USD | 0.00739 | 62.04 | -0.67% | 0.33x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 3 | SAPIEN/USD | 0.03914 | 60.01 | -0.86% | 0.24x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 4 | ENA/USD | 0.1019 | 59.96 | +0.10% | 2.50x | STRONG 75/100 | HIGH 55/100 | Watch |
| 5 | ARB/USD | 0.1007 | 59.87 | +0.10% | 12.58x | STRONG 75/100 | HIGH 60/100 | Watch |
| 6 | TAO/USD | 149.7518 | 57.51 | +0.26% | 0.72x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | HYPE/USD | 62.17 | 56.06 | -0.13% | 0.51x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TRUMP/USD | 0.7657 | 55.29 | -0.26% | 0.80x | WEAK 28/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | TRX/USD | 0.278098 | 37.52 | +0.05% | 0.56x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 10 | PUMP/USD | 0.002427 | 29.04 | -0.08% | 0.49x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04259 | 92.07 | +3.67% | 10.57x | 4598 | STRONG 100/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
