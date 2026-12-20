# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T12:01:59.386656+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50621720577
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 455a3566c3af28d26b38d53063732e3ea37cd596 (atomic ledger/results publication)
**Ledger generation:** 4779 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.12303 | 97.672 | 66.054 | +8.53% | +3.32% | 2.93x | 28.5 | 2026-12-20T12:01:52.971935+00:00 | Not calibrated | STRONG 94/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | VVV/USD | 29.805 | 73.517 | 78.467 | +4.30% | +0.30% | 0.36x | 6.7 | 2026-12-20T12:01:52.971935+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10973 | 68.127 | 73.192 | +5.02% | -1.26% | 1.13x | 9.1 | 2026-12-20T12:01:52.971935+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 4 | BASED/USD | 0.06059 | 57.325 | 59.449 | +5.39% | +0.51% | 0.53x | 18.2 | 2026-12-20T12:01:52.971935+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | PIEVERSE/USD | 3.6908 | 55.164 | 44.708 | +2.65% | -0.91% | 2.95x | 15.5 | 2026-12-20T12:01:52.971935+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | TRUST/USD | 0.08286 | 48.292 | 50.285 | +3.50% | +0.08% | 0.76x | 21.8 | 2026-12-20T12:01:52.971935+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.4889 | 46.521 | 44.208 | +1.81% | -0.23% | 1.35x | 9.4 | 2026-12-20T12:01:52.971935+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03925 | 44.785 | 41.602 | +0.62% | -0.33% | 1.48x | 2.5 | 2026-12-20T12:01:52.971935+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LINK/USD | 7.92236 | 35.730 | 41.925 | +0.26% | +0.16% | 0.30x | 3.8 | 2026-12-20T12:01:52.971935+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | EIGEN/USD | 0.0861 | 33.227 | 28.760 | +1.89% | -0.35% | 1.62x | 35.0 | 2026-12-20T12:01:52.971935+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 11 | PONS/USD | 0.1549 | 22.001 | 29.548 | +0.72% | -0.51% | 0.50x | 12.9 | 2026-12-20T12:01:52.971935+00:00 | Not calibrated | WEAK 11/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | RIVER/USD | 1.2118 | 21.617 | 22.819 | +1.19% | +0.24% | 0.76x | 36.4 | 2026-12-20T12:01:52.971935+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 78.467 | 29.805 | +0.30% | 0.36x |
| 2 | ALGO/USD | 73.192 | 0.10973 | -1.26% | 1.13x |
| 3 | USELESS/USD | 66.054 | 0.12303 | +3.32% | 2.93x |
| 4 | BASED/USD | 59.449 | 0.06059 | +0.51% | 0.53x |
| 5 | TRUST/USD | 50.285 | 0.08286 | +0.08% | 0.76x |
| 6 | PIEVERSE/USD | 44.708 | 3.6908 | -0.91% | 2.95x |
| 7 | PEARL/USD | 44.208 | 1.4889 | -0.23% | 1.35x |
| 8 | LINK/USD | 41.925 | 7.92236 | +0.16% | 0.30x |
| 9 | NIGHT/USD | 41.602 | 0.03925 | -0.33% | 1.48x |
| 10 | PONS/USD | 29.548 | 0.1549 | -0.51% | 0.50x |
| 11 | EIGEN/USD | 28.760 | 0.0861 | -0.35% | 1.62x |
| 12 | RIVER/USD | 22.819 | 1.2118 | +0.24% | 0.76x |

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

- Persisted scans: 4779; predictions: 46996; observations: 2887683.
- Matured sampled outcomes across 1/6/24/48h: 138773; gap abstentions: 45695. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50621720577 · **Generation:** 4779 · **Legacy run:** 50621720577
**Main quote time:** 2026-12-20T12:01:59.386656+00:00 · **Legacy report time:** 2026-12-20T12:02:34.265662+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.12303 | 97.67 | +3.32% | 2.93x | STRONG 100/100 | VERY_HIGH 82/100 | Watch |
| 2 | VVV/USD | 29.805 | 73.52 | +0.30% | 0.36x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 3 | ALGO/USD | 0.10973 | 68.13 | -1.26% | 1.13x | WEAK 44/100 | VERY_HIGH 72/100 | Do nothing |
| 4 | BASED/USD | 0.06059 | 57.33 | +0.51% | 0.53x | MODERATE 54/100 | EXTREME 88/100 | Do nothing |
| 5 | PIEVERSE/USD | 3.6908 | 55.16 | -0.91% | 2.95x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 6 | TRUST/USD | 0.08286 | 48.29 | +0.08% | 0.76x | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing |
| 7 | PEARL/USD | 1.4889 | 46.52 | -0.23% | 1.35x | WEAK 43/100 | HIGH 66/100 | Watch |
| 8 | NIGHT/USD | 0.03925 | 44.78 | -0.33% | 1.48x | WEAK 42/100 | HIGH 61/100 | Watch |
| 9 | LINK/USD | 7.92236 | 35.73 | +0.16% | 0.30x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 10 | EIGEN/USD | 0.0861 | 33.23 | -0.35% | 1.62x | WEAK 22/100 | VERY_HIGH 78/100 | Do nothing |
| 11 | PONS/USD | 0.1549 | 22.00 | -0.51% | 0.50x | WEAK 11/100 | EXTREME 94/100 | Do nothing |
| 12 | RIVER/USD | 1.2118 | 21.62 | +0.24% | 0.76x | WEAK 26/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.1233 | 88.92 | +3.32% | 2.93x | 4640 | STRONG 99/100 | VERY_HIGH 82/100 | Watch |
| 2 | PROS/USD | 0.6737 | 87.29 | +4.24% | 3.48x | 4648 | STRONG 89/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
