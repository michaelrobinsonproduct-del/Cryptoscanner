# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T20:25:34.496280+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49021527742
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 41076f50ace493c0e25b552f252d95608a22d905 (atomic ledger/results publication)
**Ledger generation:** 3935 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 121.25 | 94.380 | 79.793 | +6.48% | -0.08% | 3.24x | 10.7 | 2026-12-12T20:25:26.512541+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 2 | TEL/USD | 0.001357 | 87.069 | 61.151 | +6.43% | +2.18% | 2.55x | 29.5 | 2026-12-12T20:25:26.512541+00:00 | Not calibrated | STRONG 89/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | XBT/USD | 47789.6 | 83.517 | 67.770 | +1.83% | +0.15% | 4.19x | 0.0 | 2026-12-12T20:25:26.512541+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LTC/USD | 39.62 | 77.906 | 69.858 | +2.48% | -0.30% | 1.96x | 5.0 | 2026-12-12T20:25:26.512541+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.82441 | 74.405 | 70.588 | +7.34% | -0.16% | 1.46x | 37.5 | 2026-12-12T20:25:26.512541+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | SENT/USD | 0.026666 | 65.736 | 53.215 | +3.22% | -0.50% | 5.49x | 0.4 | 2026-12-12T20:25:26.512541+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78083 | 62.304 | 61.031 | +0.87% | -0.11% | 1.18x | 0.1 | 2026-12-12T20:25:26.512541+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ETH/USD | 1462.98 | 61.063 | 61.817 | +0.98% | +0.01% | 0.92x | 0.1 | 2026-12-12T20:25:26.512541+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ZEC/USD | 725.09 | 60.215 | 61.023 | +1.14% | +0.36% | 0.74x | 3.9 | 2026-12-12T20:25:26.512541+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 57.48 | 49.813 | 56.452 | +0.33% | -0.09% | 0.38x | 1.7 | 2026-12-12T20:25:26.512541+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.272119 | 49.619 | 47.353 | +1.67% | -0.17% | 1.31x | 0.8 | 2026-12-12T20:25:26.512541+00:00 | Not calibrated | MODERATE 45/100 | HIGH 66/100 | Watch | WATCH |
| 12 | UNI/USD | 3.8046 | 49.227 | 41.817 | +0.88% | -0.16% | 1.82x | 2.1 | 2026-12-12T20:25:26.512541+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 79.793 | 121.25 | -0.08% | 3.24x |
| 2 | DGAI/USD | 70.588 | 0.82441 | -0.16% | 1.46x |
| 3 | LTC/USD | 69.858 | 39.62 | -0.30% | 1.96x |
| 4 | XBT/USD | 67.770 | 47789.6 | +0.15% | 4.19x |
| 5 | ETH/USD | 61.817 | 1462.98 | +0.01% | 0.92x |
| 6 | TEL/USD | 61.151 | 0.001357 | +2.18% | 2.55x |
| 7 | XRP/USD | 61.031 | 0.78083 | -0.11% | 1.18x |
| 8 | ZEC/USD | 61.023 | 725.09 | +0.36% | 0.74x |
| 9 | SOL/USD | 56.452 | 57.48 | -0.09% | 0.38x |
| 10 | SENT/USD | 53.215 | 0.026666 | -0.50% | 5.49x |
| 11 | TRX/USD | 47.353 | 0.272119 | -0.17% | 1.31x |
| 12 | UNI/USD | 41.817 | 3.8046 | -0.16% | 1.82x |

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

- Persisted scans: 3935; predictions: 37457; observations: 2381226.
- Matured sampled outcomes across 1/6/24/48h: 108949; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 867 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49021527742 · **Generation:** 3935 · **Legacy run:** 49021527742
**Main quote time:** 2026-12-12T20:25:34.496280+00:00 · **Legacy report time:** 2026-12-12T20:26:13.970478+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD | 121.25 | 94.38 | -0.08% | 3.24x | STRONG 72/100 | HIGH 67/100 | Watch |
| 2 | TEL/USD ⭐ | 0.001357 | 87.07 | +2.18% | 2.55x | STRONG 99/100 | VERY_HIGH 79/100 | Watch |
| 3 | XBT/USD ⭐ | 47789.6 | 83.52 | +0.15% | 4.19x | STRONG 97/100 | HIGH 55/100 | Watch |
| 4 | LTC/USD | 39.62 | 77.91 | -0.30% | 1.96x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 5 | DGAI/USD | 0.82441 | 74.41 | -0.16% | 1.46x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 6 | SENT/USD | 0.026666 | 65.74 | -0.50% | 5.49x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 7 | XRP/USD | 0.78083 | 62.30 | -0.11% | 1.18x | WEAK 41/100 | HIGH 68/100 | Watch |
| 8 | ETH/USD | 1462.98 | 61.06 | +0.01% | 0.92x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 9 | ZEC/USD | 725.09 | 60.21 | +0.36% | 0.74x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 57.48 | 49.81 | -0.09% | 0.38x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TRX/USD | 0.272119 | 49.62 | -0.17% | 1.31x | MODERATE 45/100 | HIGH 66/100 | Watch |
| 12 | UNI/USD | 3.8046 | 49.23 | -0.16% | 1.82x | MODERATE 45/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47803 | 82.66 | +0.15% | 4.19x | 118911 | STRONG 96/100 | HIGH 55/100 | Watch |
| 2 | TEL/USD ⭐ | 0.001357 | 82.16 | +2.18% | 2.55x | 2503 | STRONG 96/100 | VERY_HIGH 79/100 | Watch |
| 3 | SYRUP/USD | 0.0696 | 61.28 | +0.59% | 1.12x | 1695 | MODERATE 61/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** TEL/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
