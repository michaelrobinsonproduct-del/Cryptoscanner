# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T14:07:27.683834+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50634439967
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ea0801af1f361d3cef0cf696f2884935d43992f8 (atomic ledger/results publication)
**Ledger generation:** 4788 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04114 | 90.454 | 76.786 | +5.46% | -0.27% | 5.15x | 2.4 | 2026-12-20T14:07:21.691817+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 31.335 | 82.159 | 96.647 | +9.66% | -1.92% | 0.51x | 6.7 | 2026-12-20T14:07:21.691817+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 3 | PIEVERSE/USD | 3.8439 | 74.977 | 72.080 | +6.91% | +1.57% | 0.50x | 13.5 | 2026-12-20T14:07:21.691817+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | ZEC/USD | 688.13 | 69.637 | 59.959 | +1.12% | -1.06% | 9.39x | 5.8 | 2026-12-20T14:07:21.691817+00:00 | Not calibrated | MODERATE 65/100 | HIGH 65/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10765 | 65.526 | 61.602 | +3.03% | -0.46% | 1.62x | 5.6 | 2026-12-20T14:07:21.691817+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | EIGEN/USD | 0.0888 | 63.535 | 51.898 | +5.09% | -0.67% | 3.17x | 34.0 | 2026-12-20T14:07:21.691817+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1653 | 55.337 | 67.104 | +7.48% | -1.84% | 0.74x | 18.2 | 2026-12-20T14:07:21.691817+00:00 | Not calibrated | WEAK 28/100 | EXTREME 98/100 | Do nothing | WATCH |
| 8 | LINK/USD | 7.9257 | 55.011 | 46.670 | +0.30% | -1.33% | 4.54x | 4.8 | 2026-12-20T14:07:21.691817+00:00 | Not calibrated | MODERATE 58/100 | HIGH 65/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4892 | 38.825 | 42.856 | +1.83% | -0.51% | 0.85x | 12.1 | 2026-12-20T14:07:21.691817+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | BLESS/USD | 0.00954 | 37.620 | 27.231 | +1.86% | +1.30% | 1.39x | 33.6 | 2026-12-20T14:07:21.691817+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.647 | 31.335 | -1.92% | 0.51x |
| 2 | NIGHT/USD | 76.786 | 0.04114 | -0.27% | 5.15x |
| 3 | PIEVERSE/USD | 72.080 | 3.8439 | +1.57% | 0.50x |
| 4 | PONS/USD | 67.104 | 0.1653 | -1.84% | 0.74x |
| 5 | ALGO/USD | 61.602 | 0.10765 | -0.46% | 1.62x |
| 6 | ZEC/USD | 59.959 | 688.13 | -1.06% | 9.39x |
| 7 | EIGEN/USD | 51.898 | 0.0888 | -0.67% | 3.17x |
| 8 | LINK/USD | 46.670 | 7.9257 | -1.33% | 4.54x |
| 9 | PEARL/USD | 42.856 | 1.4892 | -0.51% | 0.85x |
| 10 | BLESS/USD | 27.231 | 0.00954 | +1.30% | 1.39x |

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

- Persisted scans: 4788; predictions: 47097; observations: 2893110.
- Matured sampled outcomes across 1/6/24/48h: 139047; gap abstentions: 45767. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50634439967 · **Generation:** 4788 · **Legacy run:** 50634439967
**Main quote time:** 2026-12-20T14:07:27.683834+00:00 · **Legacy report time:** 2026-12-20T14:08:08.760741+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.04114 | 90.45 | -0.27% | 5.15x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 31.335 | 82.16 | -1.92% | 0.51x | MODERATE 46/100 | VERY_HIGH 80/100 | Do nothing |
| 3 | PIEVERSE/USD | 3.8439 | 74.98 | +1.57% | 0.50x | MODERATE 62/100 | VERY_HIGH 81/100 | Watch |
| 4 | ZEC/USD | 688.13 | 69.64 | -1.06% | 9.39x | MODERATE 65/100 | HIGH 65/100 | Watch |
| 5 | ALGO/USD | 0.10765 | 65.53 | -0.46% | 1.62x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | EIGEN/USD | 0.0888 | 63.53 | -0.67% | 3.17x | MODERATE 52/100 | VERY_HIGH 78/100 | Watch |
| 7 | PONS/USD | 0.1653 | 55.34 | -1.84% | 0.74x | WEAK 28/100 | EXTREME 98/100 | Do nothing |
| 8 | LINK/USD | 7.9257 | 55.01 | -1.33% | 4.54x | MODERATE 58/100 | HIGH 65/100 | Do nothing |
| 9 | PEARL/USD | 1.4892 | 38.82 | -0.51% | 0.85x | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | BLESS/USD | 0.00954 | 37.62 | +1.30% | 1.39x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |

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
