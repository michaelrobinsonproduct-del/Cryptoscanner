# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T03:03:02.625185+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52437380439
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5af89ebe44f1b6f30433e4fdd6e1d2f3e6eabc8e (atomic ledger/results publication)
**Ledger generation:** 5745 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11128 | 77.147 | 69.090 | +4.38% | +0.62% | 1.50x | 9.9 | 2026-12-29T03:02:54.032691+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.2213 | 69.284 | 56.308 | +0.68% | -0.40% | 3.06x | 4.5 | 2026-12-29T03:02:54.032691+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04184 | 60.060 | 51.276 | +2.45% | -0.29% | 2.02x | 19.2 | 2026-12-29T03:02:54.032691+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 4 | JTO/USD | 0.17583 | 57.822 | 56.793 | +4.16% | +0.62% | 0.79x | 6.8 | 2026-12-29T03:02:54.032691+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | VVV/USD | 37.352 | 57.008 | 64.715 | +1.73% | -0.04% | 0.25x | 4.8 | 2026-12-29T03:02:54.032691+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ADA/USD | 0.124349 | 56.941 | 42.610 | +0.71% | -0.13% | 5.15x | 5.2 | 2026-12-29T03:02:54.032691+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.08941 | 56.683 | 48.166 | +1.03% | -0.20% | 1.95x | 3.4 | 2026-12-29T03:02:54.032691+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LTC/USD | 39.93 | 56.027 | 54.429 | +0.28% | +0.05% | 1.13x | 5.0 | 2026-12-29T03:02:54.032691+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ZEC/USD | 820.21 | 49.591 | 54.798 | +0.39% | +0.03% | 0.46x | 5.9 | 2026-12-29T03:02:54.032691+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.00355 | 48.028 | 56.178 | +1.60% | +0.23% | 0.07x | 14.1 | 2026-12-29T03:02:54.032691+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.003188 | 31.729 | 34.816 | +0.54% | +0.06% | 0.66x | 3.1 | 2026-12-29T03:02:54.032691+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | TRUMP/USD | 0.7695 | 28.205 | 32.954 | +0.31% | +0.13% | 0.46x | 3.9 | 2026-12-29T03:02:54.032691+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 69.090 | 0.11128 | +0.62% | 1.50x |
| 2 | VVV/USD | 64.715 | 37.352 | -0.04% | 0.25x |
| 3 | JTO/USD | 56.793 | 0.17583 | +0.62% | 0.79x |
| 4 | NEAR/USD | 56.308 | 2.2213 | -0.40% | 3.06x |
| 5 | PUMP/USD | 56.178 | 0.00355 | +0.23% | 0.07x |
| 6 | ZEC/USD | 54.798 | 820.21 | +0.03% | 0.46x |
| 7 | LTC/USD | 54.429 | 39.93 | +0.05% | 1.13x |
| 8 | NIGHT/USD | 51.276 | 0.04184 | -0.29% | 2.02x |
| 9 | CC/USD | 48.166 | 0.08941 | -0.20% | 1.95x |
| 10 | ADA/USD | 42.610 | 0.124349 | -0.13% | 5.15x |
| 11 | PENGU/USD | 34.816 | 0.003188 | +0.06% | 0.66x |
| 12 | TRUMP/USD | 32.954 | 0.7695 | +0.13% | 0.46x |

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

- Persisted scans: 5745; predictions: 55049; observations: 3469345.
- Matured sampled outcomes across 1/6/24/48h: 167868; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1137 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52437380439 · **Generation:** 5745 · **Legacy run:** 52437380439
**Main quote time:** 2026-12-29T03:03:02.625185+00:00 · **Legacy report time:** 2026-12-29T03:03:33.282969+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11128 | 77.15 | +0.62% | 1.50x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD | 2.2213 | 69.28 | -0.40% | 3.06x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | NIGHT/USD | 0.04184 | 60.06 | -0.29% | 2.02x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 4 | JTO/USD | 0.17583 | 57.82 | +0.62% | 0.79x | MODERATE 59/100 | VERY_HIGH 74/100 | Watch |
| 5 | VVV/USD | 37.352 | 57.01 | -0.04% | 0.25x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ADA/USD | 0.124349 | 56.94 | -0.13% | 5.15x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 7 | CC/USD | 0.08941 | 56.68 | -0.20% | 1.95x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 8 | LTC/USD | 39.93 | 56.03 | +0.05% | 1.13x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 9 | ZEC/USD | 820.21 | 49.59 | +0.03% | 0.46x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 10 | PUMP/USD | 0.00355 | 48.03 | +0.23% | 0.07x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 11 | PENGU/USD | 0.003188 | 31.73 | +0.06% | 0.66x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 12 | TRUMP/USD | 0.7695 | 28.20 | +0.13% | 0.46x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11124 | 81.86 | +0.62% | 1.50x | 6588 | STRONG 96/100 | HIGH 55/100 | Watch |
| 2 | AKE/USD | 0.00041805 | 79.21 | +3.13% | 1.09x | 3781 | MODERATE 60/100 | EXTREME 96/100 | Do nothing |
| 3 | KMNO/USD | 0.01919 | 63.06 | +0.74% | 1.11x | 1442 | MODERATE 62/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
