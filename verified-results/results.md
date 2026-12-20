# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T09:31:57.819575+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50607275209
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** daaad9de3d688319cd12ebeef96aee85433c2e0c (atomic ledger/results publication)
**Ledger generation:** 4769 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.556 | 86.481 | 69.293 | +3.43% | +0.44% | 18.13x | 10.1 | 2026-12-20T09:31:51.928758+00:00 | Not calibrated | STRONG 93/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ARB/USD | 0.1133 | 68.197 | 49.645 | +2.72% | +0.71% | 3.21x | 8.8 | 2026-12-20T09:31:51.928758+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 3 | MORPHO/USD | 1.77974 | 67.066 | 52.178 | +3.74% | +0.56% | 2.21x | 11.9 | 2026-12-20T09:31:51.928758+00:00 | Not calibrated | STRONG 84/100 | HIGH 66/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.3074 | 66.104 | 66.998 | +9.17% | +0.98% | 0.42x | 21.5 | 2026-12-20T09:31:51.928758+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.10902 | 64.969 | 66.295 | +4.35% | -0.09% | 0.91x | 11.0 | 2026-12-20T09:31:51.928758+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | PIEVERSE/USD | 3.6947 | 56.798 | 48.286 | +2.76% | -1.30% | 2.91x | 10.3 | 2026-12-20T09:31:51.928758+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | EIGEN/USD | 0.0898 | 53.694 | 53.968 | +6.27% | +1.72% | 0.11x | 44.5 | 2026-12-20T09:31:51.928758+00:00 | Not calibrated | WEAK 42/100 | EXTREME 97/100 | Do nothing | WATCH |
| 8 | PONS/USD | 0.1568 | 53.673 | 38.378 | +1.95% | +0.19% | 2.43x | 12.8 | 2026-12-20T09:31:51.928758+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | PROS/USD | 0.6181 | 43.441 | 46.768 | +2.95% | +0.06% | 0.63x | 11.3 | 2026-12-20T09:31:51.928758+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.03911 | 42.328 | 39.672 | +0.26% | +0.31% | 1.11x | 2.6 | 2026-12-20T09:31:51.928758+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.4708 | 28.312 | 33.688 | +0.57% | -0.84% | 0.88x | 12.9 | 2026-12-20T09:31:51.928758+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 69.293 | 29.556 | +0.44% | 18.13x |
| 2 | RIVER/USD | 66.998 | 1.3074 | +0.98% | 0.42x |
| 3 | ALGO/USD | 66.295 | 0.10902 | -0.09% | 0.91x |
| 4 | EIGEN/USD | 53.968 | 0.0898 | +1.72% | 0.11x |
| 5 | MORPHO/USD | 52.178 | 1.77974 | +0.56% | 2.21x |
| 6 | ARB/USD | 49.645 | 0.1133 | +0.71% | 3.21x |
| 7 | PIEVERSE/USD | 48.286 | 3.6947 | -1.30% | 2.91x |
| 8 | PROS/USD | 46.768 | 0.6181 | +0.06% | 0.63x |
| 9 | NIGHT/USD | 39.672 | 0.03911 | +0.31% | 1.11x |
| 10 | PONS/USD | 38.378 | 0.1568 | +0.19% | 2.43x |
| 11 | PEARL/USD | 33.688 | 1.4708 | -0.84% | 0.88x |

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

- Persisted scans: 4769; predictions: 46892; observations: 2881653.
- Matured sampled outcomes across 1/6/24/48h: 138505; gap abstentions: 45575. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50607275209 · **Generation:** 4769 · **Legacy run:** 50607275209
**Main quote time:** 2026-12-20T09:31:57.819575+00:00 · **Legacy report time:** 2026-12-20T09:32:33.771853+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.556 | 86.48 | +0.44% | 18.13x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ARB/USD ⭐ | 0.1133 | 68.20 | +0.71% | 3.21x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 3 | MORPHO/USD ⭐ | 1.77974 | 67.07 | +0.56% | 2.21x | STRONG 94/100 | HIGH 66/100 | Consider small entry |
| 4 | RIVER/USD | 1.3074 | 66.10 | +0.98% | 0.42x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 5 | ALGO/USD | 0.10902 | 64.97 | -0.09% | 0.91x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | PIEVERSE/USD | 3.6947 | 56.80 | -1.30% | 2.91x | MODERATE 53/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | EIGEN/USD | 0.0898 | 53.69 | +1.72% | 0.11x | WEAK 42/100 | EXTREME 97/100 | Do nothing |
| 8 | PONS/USD ⭐ | 0.1568 | 53.67 | +0.19% | 2.43x | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 9 | PROS/USD | 0.6181 | 43.44 | +0.06% | 0.63x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 10 | NIGHT/USD ⭐ | 0.03911 | 42.33 | +0.31% | 1.11x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 11 | PEARL/USD | 1.4708 | 28.31 | -0.84% | 0.88x | WEAK 14/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.556 | 84.71 | +0.44% | 18.13x | 8005 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MORPHO/USD ⭐ | 1.77974 | 71.56 | +0.56% | 2.21x | 2282 | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 3 | ARB/USD ⭐ | 0.1133 | 64.07 | +0.71% | 3.21x | 2195 | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 4 | PONS/USD ⭐ | 0.1565 | 50.04 | +0.19% | 2.43x | 3702 | STRONG 75/100 | VERY_HIGH 73/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.03911 | 41.82 | +0.31% | 1.11x | 13628 | MODERATE 66/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD, ARB/USD, MORPHO/USD, PONS/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
