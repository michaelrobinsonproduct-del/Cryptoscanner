# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T13:59:16.969016+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48561540924
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8d4853302584607a08332da4c5bf8becebc243df (atomic ledger/results publication)
**Ledger generation:** 3685 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 584; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.102133 | 86.036 | 70.812 | +9.66% | +2.16% | 1.44x | 38.0 | 2026-12-10T13:59:09.119459+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VVV/USD | 26.247 | 79.979 | 93.251 | +5.60% | -1.52% | 0.43x | 1.9 | 2026-12-10T13:59:09.119459+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 3 | AAVE/USD | 94.57 | 76.379 | 62.597 | +2.06% | -0.24% | 2.50x | 6.4 | 2026-12-10T13:59:09.119459+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | FET/USD | 0.092 | 70.702 | 74.284 | +5.87% | -1.71% | 1.50x | 21.8 | 2026-12-10T13:59:09.119459+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | SUSHI/USD | 0.1334 | 70.213 | 64.167 | +6.21% | +0.83% | 1.19x | 22.5 | 2026-12-10T13:59:09.119459+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1011 | 67.162 | 54.005 | +0.90% | -0.30% | 2.46x | 9.9 | 2026-12-10T13:59:09.119459+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 7 | BLESS/USD | 0.017323 | 67.150 | 62.690 | +5.45% | +1.52% | 0.69x | 34.2 | 2026-12-10T13:59:09.119459+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5424 | 60.785 | 49.306 | +0.72% | +0.00% | 2.15x | 1.8 | 2026-12-10T13:59:09.119459+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 9 | QNT/USD | 121.23 | 60.648 | 43.773 | +0.29% | +0.38% | 32.41x | 7.5 | 2026-12-10T13:59:09.119459+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TAO/USD | 150.6017 | 59.449 | 54.415 | +0.32% | -0.30% | 1.66x | 5.6 | 2026-12-10T13:59:09.119459+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ZAMA/USD | 0.04163 | 52.861 | 40.586 | +2.41% | -0.54% | 6.71x | 14.4 | 2026-12-10T13:59:09.119459+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | TIA/USD | 0.2527 | 50.622 | 36.612 | +1.90% | -0.20% | 2.54x | 15.8 | 2026-12-10T13:59:09.119459+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.251 | 26.247 | -1.52% | 0.43x |
| 2 | FET/USD | 74.284 | 0.092 | -1.71% | 1.50x |
| 3 | CAP/USD | 70.812 | 0.102133 | +2.16% | 1.44x |
| 4 | SUSHI/USD | 64.167 | 0.1334 | +0.83% | 1.19x |
| 5 | BLESS/USD | 62.690 | 0.017323 | +1.52% | 0.69x |
| 6 | AAVE/USD | 62.597 | 94.57 | -0.24% | 2.50x |
| 7 | TAO/USD | 54.415 | 150.6017 | -0.30% | 1.66x |
| 8 | ENA/USD | 54.005 | 0.1011 | -0.30% | 2.46x |
| 9 | DOT/USD | 49.306 | 0.5424 | +0.00% | 2.15x |
| 10 | QNT/USD | 43.773 | 121.23 | +0.38% | 32.41x |
| 11 | ZAMA/USD | 40.586 | 0.04163 | -0.54% | 6.71x |
| 12 | TIA/USD | 36.612 | 0.2527 | -0.20% | 2.54x |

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

- Persisted scans: 3685; predictions: 34606; observations: 2231895.
- Matured sampled outcomes across 1/6/24/48h: 97595; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48561540924 · **Generation:** 3685 · **Legacy run:** 48561540924
**Main quote time:** 2026-12-10T13:59:16.969016+00:00 · **Legacy report time:** 2026-12-10T13:59:57.201838+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.102133 | 86.04 | +2.16% | 1.44x | STRONG 83/100 | HIGH 67/100 | Watch |
| 2 | VVV/USD | 26.247 | 79.98 | -1.52% | 0.43x | MODERATE 45/100 | VERY_HIGH 80/100 | Do nothing |
| 3 | AAVE/USD | 94.57 | 76.38 | -0.24% | 2.50x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | FET/USD | 0.092 | 70.70 | -1.71% | 1.50x | MODERATE 45/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | SUSHI/USD ⭐ | 0.1334 | 70.21 | +0.83% | 1.19x | STRONG 70/100 | VERY_HIGH 79/100 | Watch |
| 6 | ENA/USD | 0.1011 | 67.16 | -0.30% | 2.46x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 7 | BLESS/USD | 0.017323 | 67.15 | +1.52% | 0.69x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 8 | DOT/USD | 0.5424 | 60.78 | +0.00% | 2.15x | STRONG 75/100 | HIGH 55/100 | Watch |
| 9 | QNT/USD | 121.23 | 60.65 | +0.38% | 32.41x | STRONG 85/100 | HIGH 55/100 | Watch |
| 10 | TAO/USD | 150.6017 | 59.45 | -0.30% | 1.66x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 11 | ZAMA/USD | 0.04163 | 52.86 | -0.54% | 6.71x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 12 | TIA/USD | 0.2527 | 50.62 | -0.20% | 2.54x | MODERATE 50/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.102164 | 87.14 | +2.16% | 1.44x | 17765 | STRONG 84/100 | HIGH 67/100 | Watch |
| 2 | SUSHI/USD ⭐ | 0.1331 | 62.68 | +0.83% | 1.19x | 1230 | MODERATE 61/100 | VERY_HIGH 79/100 | Watch |
| 3 | MORPHO/USD | 1.30441 | 49.08 | +0.47% | 1.26x | 2998 | MODERATE 60/100 | HIGH 60/100 | Watch |

**Same-run overlap:** CAP/USD, SUSHI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
