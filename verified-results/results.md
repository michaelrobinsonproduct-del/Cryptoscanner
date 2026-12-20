# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T09:01:28.116491+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50604376569
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4620d403c433679af14a4ef73f1e2b23d16ede5b (atomic ledger/results publication)
**Ledger generation:** 4767 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.684 | 86.675 | 70.254 | +3.88% | +0.28% | 4.36x | 8.8 | 2026-12-20T09:01:23.555100+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | RIVER/USD | 1.3015 | 81.046 | 64.739 | +8.68% | +0.73% | 2.27x | 26.0 | 2026-12-20T09:01:23.555100+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10948 | 69.263 | 68.939 | +4.79% | +1.66% | 0.20x | 11.9 | 2026-12-20T09:01:23.555100+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | EIGEN/USD | 0.0871 | 61.355 | 42.299 | +3.08% | +0.81% | 3.30x | 23.0 | 2026-12-20T09:01:23.555100+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1599 | 60.025 | 52.632 | +3.97% | +1.46% | 1.01x | 12.5 | 2026-12-20T09:01:23.555100+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 3.726 | 55.489 | 49.554 | +3.63% | +0.85% | 1.17x | 19.9 | 2026-12-20T09:01:23.555100+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | PROS/USD | 0.6233 | 51.765 | 51.283 | +3.81% | -0.29% | 1.19x | 14.4 | 2026-12-20T09:01:23.555100+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | ARB/USD | 0.1127 | 44.910 | 45.728 | +2.18% | +0.09% | 0.87x | 8.9 | 2026-12-20T09:01:23.555100+00:00 | Not calibrated | WEAK 42/100 | HIGH 67/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4897 | 43.967 | 41.548 | +1.86% | -0.11% | 1.30x | 15.5 | 2026-12-20T09:01:23.555100+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 10 | NIGHT/USD | 0.03929 | 35.441 | 43.064 | +0.72% | -0.13% | 0.30x | 2.5 | 2026-12-20T09:01:23.555100+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 70.254 | 29.684 | +0.28% | 4.36x |
| 2 | ALGO/USD | 68.939 | 0.10948 | +1.66% | 0.20x |
| 3 | RIVER/USD | 64.739 | 1.3015 | +0.73% | 2.27x |
| 4 | PONS/USD | 52.632 | 0.1599 | +1.46% | 1.01x |
| 5 | PROS/USD | 51.283 | 0.6233 | -0.29% | 1.19x |
| 6 | PIEVERSE/USD | 49.554 | 3.726 | +0.85% | 1.17x |
| 7 | ARB/USD | 45.728 | 0.1127 | +0.09% | 0.87x |
| 8 | NIGHT/USD | 43.064 | 0.03929 | -0.13% | 0.30x |
| 9 | EIGEN/USD | 42.299 | 0.0871 | +0.81% | 3.30x |
| 10 | PEARL/USD | 41.548 | 1.4897 | -0.11% | 1.30x |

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

- Persisted scans: 4767; predictions: 46870; observations: 2880447.
- Matured sampled outcomes across 1/6/24/48h: 138447; gap abstentions: 45551. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50604376569 · **Generation:** 4767 · **Legacy run:** 50604376569
**Main quote time:** 2026-12-20T09:01:28.116491+00:00 · **Legacy report time:** 2026-12-20T09:01:55.501086+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.684 | 86.68 | +0.28% | 4.36x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | RIVER/USD ⭐ | 1.3015 | 81.05 | +0.73% | 2.27x | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 3 | ALGO/USD | 0.10948 | 69.26 | +1.66% | 0.20x | MODERATE 60/100 | VERY_HIGH 76/100 | Watch |
| 4 | EIGEN/USD ⭐ | 0.0871 | 61.35 | +0.81% | 3.30x | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 5 | PONS/USD ⭐ | 0.1599 | 60.02 | +1.46% | 1.01x | STRONG 70/100 | VERY_HIGH 80/100 | Watch |
| 6 | PIEVERSE/USD ⭐ | 3.726 | 55.49 | +0.85% | 1.17x | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 7 | PROS/USD | 0.6233 | 51.76 | -0.29% | 1.19x | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing |
| 8 | ARB/USD | 0.1127 | 44.91 | +0.09% | 0.87x | WEAK 42/100 | HIGH 67/100 | Watch |
| 9 | PEARL/USD | 1.4897 | 43.97 | -0.11% | 1.30x | WEAK 27/100 | VERY_HIGH 72/100 | Do nothing |
| 10 | NIGHT/USD | 0.03929 | 35.44 | -0.13% | 0.30x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.712 | 89.09 | +0.28% | 4.36x | 7614 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | RIVER/USD ⭐ | 1.3015 | 78.90 | +0.73% | 2.27x | 3093 | STRONG 89/100 | VERY_HIGH 72/100 | Watch |
| 3 | PONS/USD ⭐ | 0.16 | 77.57 | +1.46% | 1.01x | 3734 | STRONG 84/100 | VERY_HIGH 74/100 | Watch |
| 4 | EIGEN/USD ⭐ | 0.0872 | 72.13 | +0.81% | 3.30x | 2786 | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 5 | PIEVERSE/USD ⭐ | 3.726 | 71.23 | +0.85% | 1.17x | 3288 | STRONG 71/100 | VERY_HIGH 79/100 | Watch |
| 6 | LINK/USD | 7.91231 | 49.77 | +0.29% | 2.25x | 3838 | STRONG 80/100 | HIGH 55/100 | Watch |
| 7 | XDG/USD | 0.0501716 | 46.66 | +0.31% | 2.05x | 5976 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, RIVER/USD, EIGEN/USD, PONS/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
