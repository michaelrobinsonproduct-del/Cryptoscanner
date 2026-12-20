# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T08:33:23.869030+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50601591815
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0b12938aca45d9c8dcdcfed52c6b206197808507 (atomic ledger/results publication)
**Ledger generation:** 4765 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.3121 | 65.658 | 59.467 | +9.56% | -0.34% | 1.79x | 36.6 | 2026-12-20T08:33:16.379883+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 2 | VVV/USD | 29.561 | 61.043 | 67.757 | +3.45% | +0.09% | 0.28x | 8.5 | 2026-12-20T08:33:16.379883+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10783 | 59.178 | 60.034 | +3.21% | +0.63% | 0.60x | 7.4 | 2026-12-20T08:33:16.379883+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03937 | 57.440 | 44.469 | +0.92% | -0.41% | 8.47x | 2.5 | 2026-12-20T08:33:16.379883+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 5 | EIGEN/USD | 0.0884 | 46.020 | 53.130 | +4.62% | -0.79% | 0.68x | 22.8 | 2026-12-20T08:33:16.379883+00:00 | Not calibrated | WEAK 18/100 | EXTREME 93/100 | Do nothing | WATCH |
| 6 | PROS/USD | 0.6137 | 38.994 | 42.400 | +2.22% | -0.44% | 0.88x | 9.8 | 2026-12-20T08:33:16.379883+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.4826 | 38.416 | 34.039 | +1.37% | +1.00% | 0.94x | 23.6 | 2026-12-20T08:33:16.379883+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1583 | 36.584 | 45.375 | +2.93% | -0.32% | 0.28x | 12.6 | 2026-12-20T08:33:16.379883+00:00 | Not calibrated | WEAK 18/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | DOT/USD | 0.5966 | 27.879 | 30.584 | +0.25% | +0.32% | 0.57x | 8.4 | 2026-12-20T08:33:16.379883+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | PIEVERSE/USD | 3.6299 | 20.117 | 34.607 | +0.96% | -2.14% | 0.62x | 12.1 | 2026-12-20T08:33:16.379883+00:00 | Not calibrated | WEAK 10/100 | EXTREME 91/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 67.757 | 29.561 | +0.09% | 0.28x |
| 2 | ALGO/USD | 60.034 | 0.10783 | +0.63% | 0.60x |
| 3 | RIVER/USD | 59.467 | 1.3121 | -0.34% | 1.79x |
| 4 | EIGEN/USD | 53.130 | 0.0884 | -0.79% | 0.68x |
| 5 | PONS/USD | 45.375 | 0.1583 | -0.32% | 0.28x |
| 6 | NIGHT/USD | 44.469 | 0.03937 | -0.41% | 8.47x |
| 7 | PROS/USD | 42.400 | 0.6137 | -0.44% | 0.88x |
| 8 | PIEVERSE/USD | 34.607 | 3.6299 | -2.14% | 0.62x |
| 9 | PEARL/USD | 34.039 | 1.4826 | +1.00% | 0.94x |
| 10 | DOT/USD | 30.584 | 0.5966 | +0.32% | 0.57x |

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

- Persisted scans: 4765; predictions: 46850; observations: 2879241.
- Matured sampled outcomes across 1/6/24/48h: 138414; gap abstentions: 45527. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50601591815 · **Generation:** 4765 · **Legacy run:** 50601591815
**Main quote time:** 2026-12-20T08:33:23.869030+00:00 · **Legacy report time:** 2026-12-20T08:34:05.335495+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.3121 | 65.66 | -0.34% | 1.79x | WEAK 38/100 | VERY_HIGH 78/100 | Watch |
| 2 | VVV/USD | 29.561 | 61.04 | +0.09% | 0.28x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 3 | ALGO/USD | 0.10783 | 59.18 | +0.63% | 0.60x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 4 | NIGHT/USD | 0.03937 | 57.44 | -0.41% | 8.47x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 5 | EIGEN/USD | 0.0884 | 46.02 | -0.79% | 0.68x | WEAK 18/100 | EXTREME 93/100 | Do nothing |
| 6 | PROS/USD | 0.6137 | 38.99 | -0.44% | 0.88x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | PEARL/USD | 1.4826 | 38.42 | +1.00% | 0.94x | WEAK 39/100 | VERY_HIGH 79/100 | Watch |
| 8 | PONS/USD | 0.1583 | 36.58 | -0.32% | 0.28x | WEAK 18/100 | EXTREME 94/100 | Do nothing |
| 9 | DOT/USD | 0.5966 | 27.88 | +0.32% | 0.57x | WEAK 44/100 | VERY_HIGH 75/100 | Watch |
| 10 | PIEVERSE/USD | 3.6299 | 20.12 | -2.14% | 0.62x | WEAK 10/100 | EXTREME 91/100 | Do nothing |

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
