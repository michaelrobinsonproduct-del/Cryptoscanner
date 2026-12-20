# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T10:47:15.716790+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50614503115
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 42cff77f94e0a6b114783af27b8f3db9216802ab (atomic ledger/results publication)
**Ledger generation:** 4774 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11095 | 100.033 | 80.296 | +6.19% | +1.74% | 2.11x | 9.0 | 2026-12-20T10:47:08.735574+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 29.881 | 84.411 | 76.766 | +4.57% | +0.40% | 1.56x | 10.1 | 2026-12-20T10:47:08.735574+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | USELESS/USD | 0.11869 | 76.259 | 57.567 | +4.70% | +0.74% | 4.04x | 20.3 | 2026-12-20T10:47:08.735574+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6294 | 67.454 | 55.364 | +4.83% | +0.58% | 1.92x | 20.7 | 2026-12-20T10:47:08.735574+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03957 | 57.339 | 47.698 | +1.44% | +1.10% | 1.42x | 2.5 | 2026-12-20T10:47:08.735574+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 6 | RIVER/USD | 1.2332 | 43.209 | 44.180 | +2.97% | +0.59% | 0.61x | 18.6 | 2026-12-20T10:47:08.735574+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | TRUST/USD | 0.08211 | 41.754 | 43.519 | +2.56% | +0.17% | 0.74x | 21.9 | 2026-12-20T10:47:08.735574+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | EIGEN/USD | 0.0885 | 40.190 | 48.585 | +4.73% | -0.67% | 0.50x | 34.0 | 2026-12-20T10:47:08.735574+00:00 | Not calibrated | WEAK 15/100 | EXTREME 93/100 | Do nothing | WATCH |
| 9 | PONS/USD | 0.1565 | 34.610 | 36.916 | +1.76% | +0.13% | 0.71x | 12.8 | 2026-12-20T10:47:08.735574+00:00 | Not calibrated | WEAK 32/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | PEARL/USD | 1.4709 | 27.350 | 33.763 | +0.57% | -0.80% | 0.76x | 12.9 | 2026-12-20T10:47:08.735574+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 11 | PIEVERSE/USD | 3.63 | 15.350 | 33.481 | +0.96% | -2.77% | 0.57x | 14.1 | 2026-12-20T10:47:08.735574+00:00 | Not calibrated | WEAK 8/100 | EXTREME 91/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 80.296 | 0.11095 | +1.74% | 2.11x |
| 2 | VVV/USD | 76.766 | 29.881 | +0.40% | 1.56x |
| 3 | USELESS/USD | 57.567 | 0.11869 | +0.74% | 4.04x |
| 4 | PROS/USD | 55.364 | 0.6294 | +0.58% | 1.92x |
| 5 | EIGEN/USD | 48.585 | 0.0885 | -0.67% | 0.50x |
| 6 | NIGHT/USD | 47.698 | 0.03957 | +1.10% | 1.42x |
| 7 | RIVER/USD | 44.180 | 1.2332 | +0.59% | 0.61x |
| 8 | TRUST/USD | 43.519 | 0.08211 | +0.17% | 0.74x |
| 9 | PONS/USD | 36.916 | 0.1565 | +0.13% | 0.71x |
| 10 | PEARL/USD | 33.763 | 1.4709 | -0.80% | 0.76x |
| 11 | PIEVERSE/USD | 33.481 | 3.63 | -2.77% | 0.57x |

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

- Persisted scans: 4774; predictions: 46946; observations: 2884668.
- Matured sampled outcomes across 1/6/24/48h: 138659; gap abstentions: 45635. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50614503115 · **Generation:** 4774 · **Legacy run:** 50614503115
**Main quote time:** 2026-12-20T10:47:15.716790+00:00 · **Legacy report time:** 2026-12-20T10:47:52.946659+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11095 | 100.03 | +1.74% | 2.11x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 29.881 | 84.41 | +0.40% | 1.56x | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 3 | USELESS/USD ⭐ | 0.11869 | 76.26 | +0.74% | 4.04x | STRONG 93/100 | VERY_HIGH 72/100 | Watch |
| 4 | PROS/USD ⭐ | 0.6294 | 67.45 | +0.58% | 1.92x | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.03957 | 57.34 | +1.10% | 1.42x | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | RIVER/USD | 1.2332 | 43.21 | +0.59% | 0.61x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 7 | TRUST/USD | 0.08211 | 41.75 | +0.17% | 0.74x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 8 | EIGEN/USD | 0.0885 | 40.19 | -0.67% | 0.50x | WEAK 15/100 | EXTREME 93/100 | Do nothing |
| 9 | PONS/USD | 0.1565 | 34.61 | +0.13% | 0.71x | WEAK 32/100 | EXTREME 88/100 | Do nothing |
| 10 | PEARL/USD | 1.4709 | 27.35 | -0.80% | 0.76x | WEAK 14/100 | VERY_HIGH 79/100 | Do nothing |
| 11 | PIEVERSE/USD | 3.63 | 15.35 | -2.77% | 0.57x | WEAK 8/100 | EXTREME 91/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11064 | 88.86 | +1.74% | 2.11x | 6376 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 29.89 | 86.37 | +0.40% | 1.56x | 7969 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | USELESS/USD ⭐ | 0.11869 | 83.11 | +0.74% | 4.04x | 4356 | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 4 | PROS/USD ⭐ | 0.6294 | 76.55 | +0.58% | 1.92x | 4437 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.03954 | 58.55 | +1.10% | 1.42x | 13438 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, VVV/USD, USELESS/USD, PROS/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
