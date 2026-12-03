# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T05:13:51.060163+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47040508335
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 85ae170a175fad3c33e8c0bca0350fb0c0c9d2dd (atomic ledger/results publication)
**Ledger generation:** 2822 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.10217 | 64.317 | 61.585 | +5.47% | -1.28% | 1.91x | 29.4 | 2026-12-03T05:13:44.170912+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 2 | NEAR/USD | 3.19 | 58.173 | 64.709 | +1.54% | -0.41% | 0.55x | 2.2 | 2026-12-03T05:13:44.170912+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | NIGHT/USD | 0.0485 | 49.714 | 54.570 | +1.72% | -0.06% | 0.55x | 4.1 | 2026-12-03T05:13:44.170912+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | SENT/USD | 0.026706 | 42.597 | 41.913 | +1.99% | -0.63% | 1.38x | 7.5 | 2026-12-03T05:13:44.170912+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.383e-06 | 42.106 | 42.248 | +0.92% | -0.35% | 1.16x | 8.9 | 2026-12-03T05:13:44.170912+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.092808 | 42.068 | 36.514 | +0.86% | -0.34% | 1.72x | 6.1 | 2026-12-03T05:13:44.170912+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 7 | W/USD | 0.008998 | 35.386 | 39.045 | +1.40% | -0.28% | 0.77x | 4.5 | 2026-12-03T05:13:44.170912+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | TRUMP/USD | 0.7837 | 34.018 | 43.573 | +1.04% | -1.19% | 0.64x | 5.1 | 2026-12-03T05:13:44.170912+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | WIF/USD | 0.1382 | 33.327 | 33.484 | +0.88% | +0.07% | 0.95x | 7.2 | 2026-12-03T05:13:44.170912+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | TIA/USD | 0.329 | 30.589 | 37.529 | +1.32% | -0.12% | 0.37x | 6.1 | 2026-12-03T05:13:44.170912+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 64.709 | 3.19 | -0.41% | 0.55x |
| 2 | USELESS/USD | 61.585 | 0.10217 | -1.28% | 1.91x |
| 3 | NIGHT/USD | 54.570 | 0.0485 | -0.06% | 0.55x |
| 4 | TRUMP/USD | 43.573 | 0.7837 | -1.19% | 0.64x |
| 5 | PEPE/USD | 42.248 | 3.383e-06 | -0.35% | 1.16x |
| 6 | SENT/USD | 41.913 | 0.026706 | -0.63% | 1.38x |
| 7 | W/USD | 39.045 | 0.008998 | -0.28% | 0.77x |
| 8 | TIA/USD | 37.529 | 0.329 | -0.12% | 0.37x |
| 9 | CAP/USD | 36.514 | 0.092808 | -0.34% | 1.72x |
| 10 | WIF/USD | 33.484 | 0.1382 | +0.07% | 0.95x |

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

- Persisted scans: 2822; predictions: 25902; observations: 1711509.
- Matured sampled outcomes across 1/6/24/48h: 72203; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 382 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47040508335 · **Generation:** 2822 · **Legacy run:** 47040508335
**Main quote time:** 2026-12-03T05:13:51.060163+00:00 · **Legacy report time:** 2026-12-03T05:14:49.226773+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.10217 | 64.32 | -1.28% | 1.91x | WEAK 42/100 | VERY_HIGH 77/100 | Do nothing |
| 2 | NEAR/USD | 3.19 | 58.17 | -0.41% | 0.55x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | NIGHT/USD | 0.0485 | 49.71 | -0.06% | 0.55x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | SENT/USD | 0.026706 | 42.60 | -0.63% | 1.38x | WEAK 41/100 | HIGH 66/100 | Watch |
| 5 | PEPE/USD | 3.383e-06 | 42.11 | -0.35% | 1.16x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 6 | CAP/USD | 0.092808 | 42.07 | -0.34% | 1.72x | WEAK 41/100 | HIGH 66/100 | Watch |
| 7 | W/USD | 0.008998 | 35.39 | -0.28% | 0.77x | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | TRUMP/USD | 0.7837 | 34.02 | -1.19% | 0.64x | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | WIF/USD | 0.1382 | 33.33 | +0.07% | 0.95x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 10 | TIA/USD | 0.329 | 30.59 | -0.12% | 0.37x | WEAK 20/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
