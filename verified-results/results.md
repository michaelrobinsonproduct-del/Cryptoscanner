# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T00:26:12.418219+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48680546276
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1d87973bb727513ca9fbcbeb6db43eefb0ff47d7 (atomic ledger/results publication)
**Ledger generation:** 3737 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09719 | 66.006 | 54.418 | +0.65% | +0.36% | 1.98x | 10.3 | 2026-12-11T00:26:05.781200+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LTC/USD | 36.17 | 63.458 | 54.954 | +0.39% | +0.53% | 1.59x | 5.5 | 2026-12-11T00:26:05.781200+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.6252 | 56.294 | 54.477 | +0.25% | +0.27% | 1.05x | 4.6 | 2026-12-11T00:26:05.781200+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XMR/USD | 345.2 | 45.279 | 44.288 | +0.50% | +0.25% | 0.97x | 16.5 | 2026-12-11T00:26:05.781200+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CAP/USD | 0.100696 | 43.899 | 39.340 | +0.39% | +0.27% | 1.32x | 6.1 | 2026-12-11T00:26:05.781200+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XPL/USD | 0.02372 | 31.566 | 38.020 | +0.76% | +0.25% | 0.23x | 4.2 | 2026-12-11T00:26:05.781200+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | XTEN/USD | 0.1689 | 30.846 | 33.538 | +0.60% | +0.18% | 0.64x | 5.9 | 2026-12-11T00:26:05.781200+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1062 | 27.909 | 31.014 | +0.57% | +0.28% | 0.55x | 9.4 | 2026-12-11T00:26:05.781200+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | STRN/USD | 0.090652 | 23.598 | 39.716 | +1.52% | -1.63% | 0.21x | 37.6 | 2026-12-11T00:26:05.781200+00:00 | Not calibrated | WEAK 2/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 54.954 | 36.17 | +0.53% | 1.59x |
| 2 | NEAR/USD | 54.477 | 2.6252 | +0.27% | 1.05x |
| 3 | ALGO/USD | 54.418 | 0.09719 | +0.36% | 1.98x |
| 4 | XMR/USD | 44.288 | 345.2 | +0.25% | 0.97x |
| 5 | STRN/USD | 39.716 | 0.090652 | -1.63% | 0.21x |
| 6 | CAP/USD | 39.340 | 0.100696 | +0.27% | 1.32x |
| 7 | XPL/USD | 38.020 | 0.02372 | +0.25% | 0.23x |
| 8 | XTEN/USD | 33.538 | 0.1689 | +0.18% | 0.64x |
| 9 | PONS/USD | 31.014 | 0.1062 | +0.28% | 0.55x |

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

- Persisted scans: 3737; predictions: 35106; observations: 2262626.
- Matured sampled outcomes across 1/6/24/48h: 99800; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 654 (sampled only; not a success-rate estimate).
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

**Writer:** 48680546276 · **Generation:** 3737 · **Legacy run:** 48680546276
**Main quote time:** 2026-12-11T00:26:12.418219+00:00 · **Legacy report time:** 2026-12-11T00:26:55.472820+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09719 | 66.01 | +0.36% | 1.98x | STRONG 83/100 | HIGH 61/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 36.17 | 63.46 | +0.53% | 1.59x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.6252 | 56.29 | +0.27% | 1.05x | STRONG 73/100 | HIGH 62/100 | Watch |
| 4 | XMR/USD | 345.2 | 45.28 | +0.25% | 0.97x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 5 | CAP/USD | 0.100696 | 43.90 | +0.27% | 1.32x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 6 | XPL/USD | 0.02372 | 31.57 | +0.25% | 0.23x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 7 | XTEN/USD | 0.1689 | 30.85 | +0.18% | 0.64x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 8 | PONS/USD | 0.1062 | 27.91 | +0.28% | 0.55x | WEAK 44/100 | VERY_HIGH 75/100 | Watch |
| 9 | STRN/USD | 0.090652 | 23.60 | -1.63% | 0.21x | WEAK 2/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 36.15 | 54.39 | +0.53% | 1.59x | 13636 | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD | 0.5709 | 51.70 | +0.12% | 2.31x | 4601 | STRONG 71/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.09718 | 49.70 | +0.36% | 1.98x | 13574 | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 4 | AVAX/USD | 5.589 | 48.98 | +0.16% | 7.32x | 3129 | MODERATE 69/100 | HIGH 55/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.6252 | 46.87 | +0.27% | 1.05x | 15454 | MODERATE 68/100 | HIGH 62/100 | Watch |
| 6 | DOT/USD | 0.5339 | 42.49 | +0.19% | 1.63x | 9506 | MODERATE 56/100 | HIGH 55/100 | Watch |
| 7 | HBAR/USD | 0.04671 | 36.02 | +0.06% | 1.47x | 4753 | MODERATE 53/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ALGO/USD, LTC/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
