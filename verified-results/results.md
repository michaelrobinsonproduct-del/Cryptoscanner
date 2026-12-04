# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T09:09:01.433204+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47303129073
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 955514c7c33f24e85987f74dd3d66e41f5d58f8d (atomic ledger/results publication)
**Ledger generation:** 2978 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.0997 | 93.795 | 89.144 | +6.10% | +0.86% | 1.04x | 17.1 | 2026-12-04T09:08:57.534336+00:00 | Not calibrated | STRONG 77/100 | HIGH 68/100 | Watch | WATCH |
| 2 | STABLE/USD | 0.02313 | 53.015 | 57.517 | +6.84% | -1.07% | 1.09x | 38.9 | 2026-12-04T09:08:57.534336+00:00 | Not calibrated | WEAK 22/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | TRIA/USD | 0.00259 | 42.715 | 39.791 | +3.23% | +0.47% | 1.06x | 27.0 | 2026-12-04T09:08:57.534336+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | XPL/USD | 0.04591 | 36.294 | 31.800 | +0.44% | +1.32% | 0.79x | 10.9 | 2026-12-04T09:08:57.534336+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | CAP/USD | 0.091086 | 34.913 | 39.312 | +1.16% | +0.70% | 0.21x | 3.0 | 2026-12-04T09:08:57.534336+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | WIF/USD | 0.1366 | 33.889 | 37.050 | +1.19% | +0.96% | 0.20x | 7.3 | 2026-12-04T09:08:57.534336+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.8257 | 32.681 | 36.650 | +0.88% | +0.91% | 0.15x | 24.3 | 2026-12-04T09:08:57.534336+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 2.5904 | 22.244 | 32.978 | +1.03% | -0.98% | 0.41x | 14.3 | 2026-12-04T09:08:57.534336+00:00 | Not calibrated | WEAK 11/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 89.144 | 0.0997 | +0.86% | 1.04x |
| 2 | STABLE/USD | 57.517 | 0.02313 | -1.07% | 1.09x |
| 3 | TRIA/USD | 39.791 | 0.00259 | +0.47% | 1.06x |
| 4 | CAP/USD | 39.312 | 0.091086 | +0.70% | 0.21x |
| 5 | WIF/USD | 37.050 | 0.1366 | +0.96% | 0.20x |
| 6 | TRUMP/USD | 36.650 | 0.8257 | +0.91% | 0.15x |
| 7 | PIEVERSE/USD | 32.978 | 2.5904 | -0.98% | 0.41x |
| 8 | XPL/USD | 31.800 | 0.04591 | +1.32% | 0.79x |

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

- Persisted scans: 2978; predictions: 27181; observations: 1806563.
- Matured sampled outcomes across 1/6/24/48h: 74877; gap abstentions: 29701. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47303129073 · **Generation:** 2978 · **Legacy run:** 47303129073
**Main quote time:** 2026-12-04T09:09:01.433204+00:00 · **Legacy report time:** 2026-12-04T09:09:40.031887+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.0997 | 93.80 | +0.86% | 1.04x | STRONG 87/100 | HIGH 68/100 | Watch |
| 2 | STABLE/USD | 0.02313 | 53.01 | -1.07% | 1.09x | WEAK 22/100 | EXTREME 89/100 | Do nothing |
| 3 | TRIA/USD ⭐ | 0.00259 | 42.71 | +0.47% | 1.06x | MODERATE 56/100 | EXTREME 86/100 | Do nothing |
| 4 | XPL/USD | 0.04591 | 36.29 | +1.32% | 0.79x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |
| 5 | CAP/USD | 0.091086 | 34.91 | +0.70% | 0.21x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 6 | WIF/USD | 0.1366 | 33.89 | +0.96% | 0.20x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 7 | TRUMP/USD | 0.8257 | 32.68 | +0.91% | 0.15x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 8 | PIEVERSE/USD | 2.5904 | 22.24 | -0.98% | 0.41x | WEAK 11/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09957 | 87.72 | +0.86% | 1.04x | 51040 | STRONG 84/100 | HIGH 68/100 | Watch |
| 2 | TRIA/USD ⭐ | 0.00259 | 62.81 | +0.47% | 1.06x | 2824 | MODERATE 66/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** ALGO/USD, TRIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
