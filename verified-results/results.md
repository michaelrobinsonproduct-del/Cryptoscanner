# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T16:00:16.150962+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49838859261
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 912c0111c90b6db65c3d0e3c21166ba37e4121eb (atomic ledger/results publication)
**Ledger generation:** 4397 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 147.3677 | 72.329 | 65.315 | +2.05% | -0.17% | 1.79x | 8.0 | 2026-12-16T16:00:08.934155+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.7897 | 60.697 | 53.621 | +4.18% | -1.58% | 4.85x | 21.6 | 2026-12-16T16:00:08.934155+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | PEPE/USD | 3.552e-06 | 58.901 | 61.296 | +2.75% | +0.28% | 0.62x | 5.6 | 2026-12-16T16:00:08.934155+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | VVV/USD | 23.569 | 54.192 | 61.141 | +2.39% | -0.89% | 0.75x | 10.2 | 2026-12-16T16:00:08.934155+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | INJ/USD | 4.71 | 53.098 | 37.354 | +0.73% | +0.15% | 9.21x | 6.4 | 2026-12-16T16:00:08.934155+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 6 | SENT/USD | 0.023615 | 51.986 | 53.474 | +4.14% | -0.72% | 1.21x | 12.7 | 2026-12-16T16:00:08.934155+00:00 | Not calibrated | WEAK 31/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | PIEVERSE/USD | 4.5254 | 46.666 | 41.164 | +2.91% | +0.17% | 1.47x | 24.8 | 2026-12-16T16:00:08.934155+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | AVAX/USD | 5.512 | 44.073 | 40.516 | +0.40% | -0.27% | 1.49x | 5.4 | 2026-12-16T16:00:08.934155+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 9 | BASED/USD | 0.05062 | 41.252 | 44.132 | +2.41% | +0.06% | 0.68x | 17.8 | 2026-12-16T16:00:08.934155+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | ENA/USD | 0.0981 | 34.348 | 45.996 | +1.76% | -0.91% | 0.29x | 20.4 | 2026-12-16T16:00:08.934155+00:00 | Not calibrated | WEAK 12/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | ZEREBRO/USD | 0.02176 | 34.022 | 25.932 | +0.60% | +0.79% | 1.42x | 18.4 | 2026-12-16T16:00:08.934155+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | FIL/USD | 0.3803 | 33.184 | 37.724 | +1.39% | +0.26% | 0.41x | 7.9 | 2026-12-16T16:00:08.934155+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 65.315 | 147.3677 | -0.17% | 1.79x |
| 2 | PEPE/USD | 61.296 | 3.552e-06 | +0.28% | 0.62x |
| 3 | VVV/USD | 61.141 | 23.569 | -0.89% | 0.75x |
| 4 | TRUMP/USD | 53.621 | 0.7897 | -1.58% | 4.85x |
| 5 | SENT/USD | 53.474 | 0.023615 | -0.72% | 1.21x |
| 6 | ENA/USD | 45.996 | 0.0981 | -0.91% | 0.29x |
| 7 | BASED/USD | 44.132 | 0.05062 | +0.06% | 0.68x |
| 8 | PIEVERSE/USD | 41.164 | 4.5254 | +0.17% | 1.47x |
| 9 | AVAX/USD | 40.516 | 5.512 | -0.27% | 1.49x |
| 10 | FIL/USD | 37.724 | 0.3803 | +0.26% | 0.41x |
| 11 | INJ/USD | 37.354 | 4.71 | +0.15% | 9.21x |
| 12 | ZEREBRO/USD | 25.932 | 0.02176 | +0.79% | 1.42x |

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

- Persisted scans: 4397; predictions: 42657; observations: 2658250.
- Matured sampled outcomes across 1/6/24/48h: 125453; gap abstentions: 40027. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49838859261 · **Generation:** 4397 · **Legacy run:** 49838859261
**Main quote time:** 2026-12-16T16:00:16.150962+00:00 · **Legacy report time:** 2026-12-16T16:00:54.197132+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 147.3677 | 72.33 | -0.17% | 1.79x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 2 | TRUMP/USD | 0.7897 | 60.70 | -1.58% | 4.85x | MODERATE 50/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | PEPE/USD | 3.552e-06 | 58.90 | +0.28% | 0.62x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 4 | VVV/USD | 23.569 | 54.19 | -0.89% | 0.75x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |
| 5 | INJ/USD | 4.71 | 53.10 | +0.15% | 9.21x | STRONG 72/100 | HIGH 60/100 | Watch |
| 6 | SENT/USD | 0.023615 | 51.99 | -0.72% | 1.21x | WEAK 31/100 | EXTREME 86/100 | Do nothing |
| 7 | PIEVERSE/USD ⭐ | 4.5254 | 46.67 | +0.17% | 1.47x | MODERATE 58/100 | VERY_HIGH 72/100 | Watch |
| 8 | AVAX/USD | 5.512 | 44.07 | -0.27% | 1.49x | WEAK 42/100 | HIGH 61/100 | Watch |
| 9 | BASED/USD | 0.05062 | 41.25 | +0.06% | 0.68x | WEAK 36/100 | VERY_HIGH 81/100 | Watch |
| 10 | ENA/USD | 0.0981 | 34.35 | -0.91% | 0.29x | WEAK 12/100 | EXTREME 88/100 | Do nothing |
| 11 | ZEREBRO/USD | 0.02176 | 34.02 | +0.79% | 1.42x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 12 | FIL/USD | 0.3803 | 33.18 | +0.26% | 0.41x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 4.5243 | 60.92 | +0.17% | 1.47x | 3068 | MODERATE 65/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
