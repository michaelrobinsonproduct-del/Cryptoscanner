# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T06:30:25.576062+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48728059232
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0c1787badc70ee60e1f713a62ce18ecd8664e568 (atomic ledger/results publication)
**Ledger generation:** 3768 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.12602 | 111.775 | 92.667 | +7.44% | +0.82% | 3.14x | 12.7 | 2026-12-11T06:30:18.576748+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 36.57 | 67.960 | 64.123 | +1.50% | +0.16% | 1.30x | 2.7 | 2026-12-11T06:30:18.576748+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5725 | 66.856 | 50.895 | +0.40% | +0.19% | 11.70x | 1.7 | 2026-12-11T06:30:18.576748+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0471527 | 61.455 | 45.600 | +0.55% | +0.17% | 2.63x | 0.4 | 2026-12-11T06:30:18.576748+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09922 | 59.906 | 69.251 | +2.75% | -1.29% | 0.71x | 10.1 | 2026-12-11T06:30:18.576748+00:00 | Not calibrated | WEAK 30/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | XMR/USD | 345.62 | 56.586 | 53.026 | +0.63% | -0.57% | 1.64x | 5.2 | 2026-12-11T06:30:18.576748+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ADA/USD | 0.125101 | 52.958 | 41.925 | +0.66% | +0.26% | 1.97x | 6.0 | 2026-12-11T06:30:18.576748+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 8 | RIVER/USD | 0.7208 | 47.042 | 54.390 | +11.60% | -2.65% | 1.59x | 43.0 | 2026-12-11T06:30:18.576748+00:00 | Not calibrated | WEAK 29/100 | EXTREME 99/100 | Do nothing | WATCH |
| 9 | DGAI/USD | 0.77382 | 44.805 | 45.811 | +2.15% | +0.16% | 0.82x | 27.3 | 2026-12-11T06:30:18.576748+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | HBAR/USD | 0.04702 | 42.272 | 38.412 | +0.88% | +0.73% | 1.02x | 4.3 | 2026-12-11T06:30:18.576748+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 11 | SENT/USD | 0.023473 | 33.522 | 34.728 | +1.13% | -0.28% | 1.02x | 8.1 | 2026-12-11T06:30:18.576748+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | CAP/USD | 0.10235 | 29.882 | 39.134 | +2.04% | -0.68% | 0.42x | 28.0 | 2026-12-11T06:30:18.576748+00:00 | Not calibrated | WEAK 10/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 92.667 | 0.12602 | +0.82% | 3.14x |
| 2 | ALGO/USD | 69.251 | 0.09922 | -1.29% | 0.71x |
| 3 | LTC/USD | 64.123 | 36.57 | +0.16% | 1.30x |
| 4 | RIVER/USD | 54.390 | 0.7208 | -2.65% | 1.59x |
| 5 | XMR/USD | 53.026 | 345.62 | -0.57% | 1.64x |
| 6 | SUI/USD | 50.895 | 0.5725 | +0.19% | 11.70x |
| 7 | DGAI/USD | 45.811 | 0.77382 | +0.16% | 0.82x |
| 8 | XDG/USD | 45.600 | 0.0471527 | +0.17% | 2.63x |
| 9 | ADA/USD | 41.925 | 0.125101 | +0.26% | 1.97x |
| 10 | CAP/USD | 39.134 | 0.10235 | -0.68% | 0.42x |
| 11 | HBAR/USD | 38.412 | 0.04702 | +0.73% | 1.02x |
| 12 | SENT/USD | 34.728 | 0.023473 | -0.28% | 1.02x |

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

- Persisted scans: 3768; predictions: 35467; observations: 2281061.
- Matured sampled outcomes across 1/6/24/48h: 100902; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 687 (sampled only; not a success-rate estimate).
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

**Writer:** 48728059232 · **Generation:** 3768 · **Legacy run:** 48728059232
**Main quote time:** 2026-12-11T06:30:25.576062+00:00 · **Legacy report time:** 2026-12-11T06:31:18.070330+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.12602 | 111.78 | +0.82% | 3.14x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 36.57 | 67.96 | +0.16% | 1.30x | STRONG 79/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5725 | 66.86 | +0.19% | 11.70x | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0471527 | 61.45 | +0.17% | 2.63x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | ALGO/USD | 0.09922 | 59.91 | -1.29% | 0.71x | WEAK 30/100 | EXTREME 86/100 | Do nothing |
| 6 | XMR/USD | 345.62 | 56.59 | -0.57% | 1.64x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 7 | ADA/USD | 0.125101 | 52.96 | +0.26% | 1.97x | STRONG 71/100 | HIGH 55/100 | Watch |
| 8 | RIVER/USD | 0.7208 | 47.04 | -2.65% | 1.59x | WEAK 29/100 | EXTREME 99/100 | Do nothing |
| 9 | DGAI/USD | 0.77382 | 44.81 | +0.16% | 0.82x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | HBAR/USD ⭐ | 0.04702 | 42.27 | +0.73% | 1.02x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 11 | SENT/USD | 0.023473 | 33.52 | -0.28% | 1.02x | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | CAP/USD | 0.10235 | 29.88 | -0.68% | 0.42x | WEAK 10/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.126275 | 94.94 | +0.82% | 3.14x | 8936 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 36.56 | 60.40 | +0.16% | 1.30x | 14105 | STRONG 75/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD | 0.78199 | 58.54 | +0.26% | 2.18x | 24891 | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0471527 | 57.40 | +0.17% | 2.63x | 5421 | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.5723 | 54.37 | +0.19% | 11.70x | 4654 | STRONG 82/100 | HIGH 55/100 | Watch |
| 6 | HBAR/USD ⭐ | 0.04705 | 48.98 | +0.73% | 1.02x | 4549 | MODERATE 69/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XLM/USD, LTC/USD, SUI/USD, XDG/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
