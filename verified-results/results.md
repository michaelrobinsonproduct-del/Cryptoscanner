# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T23:10:17.965647+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51459648327
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6577bd6c0907f5599ea5ccd862393fc1bd660f8a (atomic ledger/results publication)
**Ledger generation:** 5207 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 32.187 | 93.698 | 89.504 | +8.88% | +0.53% | 1.16x | 6.9 | 2026-12-23T23:10:08.686275+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 2 | WLD/USD | 0.2563 | 67.773 | 52.383 | +2.89% | +0.08% | 3.46x | 7.8 | 2026-12-23T23:10:08.686275+00:00 | Not calibrated | STRONG 79/100 | HIGH 60/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002763 | 66.229 | 71.778 | +5.18% | +0.14% | 0.37x | 10.9 | 2026-12-23T23:10:08.686275+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1255 | 60.560 | 61.737 | +3.21% | +0.08% | 0.84x | 8.0 | 2026-12-23T23:10:08.686275+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 5 | OCEAN/USD | 0.11424 | 57.347 | 35.064 | +1.12% | +1.46% | 3.37x | 7.9 | 2026-12-23T23:10:08.686275+00:00 | Not calibrated | STRONG 84/100 | HIGH 67/100 | Watch | WATCH |
| 6 | TAO/USD | 168.1284 | 53.797 | 54.513 | +0.49% | +0.01% | 0.92x | 7.8 | 2026-12-23T23:10:08.686275+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PAXG/USD | 3599.12 | 53.036 | 37.594 | +0.32% | +0.09% | 16.67x | 1.1 | 2026-12-23T23:10:08.686275+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 8 | VIRTUAL/USD | 0.3082 | 51.292 | 58.705 | +4.23% | +0.13% | 0.19x | 6.5 | 2026-12-23T23:10:08.686275+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | ONDO/USD | 0.1605 | 48.005 | 52.408 | +2.35% | +0.23% | 0.44x | 6.9 | 2026-12-23T23:10:08.686275+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.284519 | 35.179 | 43.700 | +0.55% | +0.03% | 0.13x | 1.4 | 2026-12-23T23:10:08.686275+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1353 | 23.404 | 29.367 | +0.82% | +0.45% | 0.18x | 14.8 | 2026-12-23T23:10:08.686275+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 89.504 | 32.187 | +0.53% | 1.16x |
| 2 | PUMP/USD | 71.778 | 0.002763 | +0.14% | 0.37x |
| 3 | ENA/USD | 61.737 | 0.1255 | +0.08% | 0.84x |
| 4 | VIRTUAL/USD | 58.705 | 0.3082 | +0.13% | 0.19x |
| 5 | TAO/USD | 54.513 | 168.1284 | +0.01% | 0.92x |
| 6 | ONDO/USD | 52.408 | 0.1605 | +0.23% | 0.44x |
| 7 | WLD/USD | 52.383 | 0.2563 | +0.08% | 3.46x |
| 8 | TRX/USD | 43.700 | 0.284519 | +0.03% | 0.13x |
| 9 | PAXG/USD | 37.594 | 3599.12 | +0.09% | 16.67x |
| 10 | OCEAN/USD | 35.064 | 0.11424 | +1.46% | 3.37x |
| 11 | PONS/USD | 29.367 | 0.1353 | +0.45% | 0.18x |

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

- Persisted scans: 5207; predictions: 50323; observations: 3144660.
- Matured sampled outcomes across 1/6/24/48h: 148419; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 51459648327 · **Generation:** 5207 · **Legacy run:** 51459648327
**Main quote time:** 2026-12-23T23:10:17.965647+00:00 · **Legacy report time:** 2026-12-23T23:11:18.631682+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 32.187 | 93.70 | +0.53% | 1.16x | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | WLD/USD ⭐ | 0.2563 | 67.77 | +0.08% | 3.46x | STRONG 89/100 | HIGH 60/100 | Watch |
| 3 | PUMP/USD | 0.002763 | 66.23 | +0.14% | 0.37x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 4 | ENA/USD | 0.1255 | 60.56 | +0.08% | 0.84x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 5 | OCEAN/USD | 0.11424 | 57.35 | +1.46% | 3.37x | STRONG 84/100 | HIGH 67/100 | Watch |
| 6 | TAO/USD | 168.1284 | 53.80 | +0.01% | 0.92x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 7 | PAXG/USD | 3599.12 | 53.04 | +0.09% | 16.67x | STRONG 72/100 | HIGH 60/100 | Watch |
| 8 | VIRTUAL/USD | 0.3082 | 51.29 | +0.13% | 0.19x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 9 | ONDO/USD | 0.1605 | 48.01 | +0.23% | 0.44x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.284519 | 35.18 | +0.03% | 0.13x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 11 | PONS/USD | 0.1353 | 23.40 | +0.45% | 0.18x | WEAK 37/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 32.187 | 82.96 | +0.53% | 1.16x | 8519 | STRONG 86/100 | HIGH 62/100 | Watch |
| 2 | WLD/USD ⭐ | 0.2563 | 68.55 | +0.08% | 3.46x | 5421 | STRONG 84/100 | HIGH 66/100 | Watch |

**Same-run overlap:** VVV/USD, WLD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
