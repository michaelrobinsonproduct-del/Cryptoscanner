# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T11:03:40.922623+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50615933455
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6831cf8844e93ab2271012165f556946c7cd0f4b (atomic ledger/results publication)
**Ledger generation:** 4775 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11136 | 94.614 | 81.186 | +6.58% | -0.31% | 4.23x | 11.7 | 2026-12-20T11:03:34.703477+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VVV/USD | 29.762 | 82.159 | 70.004 | +4.15% | -0.57% | 5.37x | 17.8 | 2026-12-20T11:03:34.703477+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.11716 | 54.550 | 48.833 | +3.35% | -0.77% | 1.96x | 18.8 | 2026-12-20T11:03:34.703477+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | PONS/USD | 0.159 | 53.228 | 48.381 | +3.38% | +1.34% | 0.81x | 12.6 | 2026-12-20T11:03:34.703477+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | PROS/USD | 0.6236 | 50.036 | 50.955 | +3.86% | -1.31% | 1.56x | 16.0 | 2026-12-20T11:03:34.703477+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.03942 | 47.136 | 44.924 | +1.05% | -0.86% | 1.65x | 2.5 | 2026-12-20T11:03:34.703477+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 7 | EIGEN/USD | 0.0865 | 46.146 | 37.918 | +2.37% | -1.35% | 39.71x | 23.2 | 2026-12-20T11:03:34.703477+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.4814 | 40.395 | 35.502 | +1.29% | +0.55% | 1.21x | 19.6 | 2026-12-20T11:03:34.703477+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | PIEVERSE/USD | 3.6794 | 36.115 | 36.437 | +2.33% | +0.86% | 0.54x | 27.5 | 2026-12-20T11:03:34.703477+00:00 | Not calibrated | WEAK 38/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 81.186 | 0.11136 | -0.31% | 4.23x |
| 2 | VVV/USD | 70.004 | 29.762 | -0.57% | 5.37x |
| 3 | PROS/USD | 50.955 | 0.6236 | -1.31% | 1.56x |
| 4 | USELESS/USD | 48.833 | 0.11716 | -0.77% | 1.96x |
| 5 | PONS/USD | 48.381 | 0.159 | +1.34% | 0.81x |
| 6 | NIGHT/USD | 44.924 | 0.03942 | -0.86% | 1.65x |
| 7 | EIGEN/USD | 37.918 | 0.0865 | -1.35% | 39.71x |
| 8 | PIEVERSE/USD | 36.437 | 3.6794 | +0.86% | 0.54x |
| 9 | PEARL/USD | 35.502 | 1.4814 | +0.55% | 1.21x |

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

- Persisted scans: 4775; predictions: 46955; observations: 2885271.
- Matured sampled outcomes across 1/6/24/48h: 138688; gap abstentions: 45647. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50615933455 · **Generation:** 4775 · **Legacy run:** 50615933455
**Main quote time:** 2026-12-20T11:03:40.922623+00:00 · **Legacy report time:** 2026-12-20T11:04:12.040467+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11136 | 94.61 | -0.31% | 4.23x | STRONG 72/100 | HIGH 67/100 | Watch |
| 2 | VVV/USD | 29.762 | 82.16 | -0.57% | 5.37x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 3 | USELESS/USD | 0.11716 | 54.55 | -0.77% | 1.96x | WEAK 42/100 | VERY_HIGH 72/100 | Watch |
| 4 | PONS/USD | 0.159 | 53.23 | +1.34% | 0.81x | MODERATE 52/100 | VERY_HIGH 80/100 | Watch |
| 5 | PROS/USD | 0.6236 | 50.04 | -1.31% | 1.56x | WEAK 40/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | NIGHT/USD | 0.03942 | 47.14 | -0.86% | 1.65x | WEAK 44/100 | HIGH 61/100 | Watch |
| 7 | EIGEN/USD | 0.0865 | 46.15 | -1.35% | 39.71x | WEAK 43/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | PEARL/USD ⭐ | 1.4814 | 40.39 | +0.55% | 1.21x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 9 | PIEVERSE/USD | 3.6794 | 36.12 | +0.86% | 0.54x | WEAK 38/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4811 | 43.53 | +0.55% | 1.21x | 7820 | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
