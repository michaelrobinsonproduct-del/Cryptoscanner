# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T12:16:57.554026+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50623204718
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 04ce02677d99fbf8e099610da1dcc799ca1c651b (atomic ledger/results publication)
**Ledger generation:** 4780 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.955 | 78.548 | 80.668 | +4.83% | +0.54% | 0.52x | 10.7 | 2026-12-20T12:16:52.658418+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | BASED/USD | 0.06234 | 78.279 | 67.816 | +8.44% | +2.75% | 0.67x | 16.1 | 2026-12-20T12:16:52.658418+00:00 | Not calibrated | MODERATE 64/100 | EXTREME 88/100 | Do nothing | WATCH |
| 3 | PIEVERSE/USD | 3.6968 | 64.220 | 44.675 | +2.82% | +0.91% | 5.23x | 17.6 | 2026-12-20T12:16:52.658418+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.12373 | 62.851 | 67.214 | +9.15% | +0.00% | 0.56x | 26.1 | 2026-12-20T12:16:52.658418+00:00 | Not calibrated | WEAK 41/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.03971 | 59.547 | 49.927 | +1.79% | +1.12% | 1.40x | 2.5 | 2026-12-20T12:16:52.658418+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.4859 | 55.955 | 41.742 | +1.60% | -0.11% | 2.48x | 11.4 | 2026-12-20T12:16:52.658418+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10846 | 54.414 | 64.622 | +3.81% | -0.61% | 0.29x | 9.2 | 2026-12-20T12:16:52.658418+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | EIGEN/USD | 0.087 | 50.097 | 42.265 | +2.96% | +1.05% | 1.26x | 23.0 | 2026-12-20T12:16:52.658418+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | LINK/USD | 7.93451 | 35.351 | 43.615 | +0.41% | +0.12% | 0.12x | 2.3 | 2026-12-20T12:16:52.658418+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1542 | 26.786 | 29.561 | +0.26% | -0.06% | 0.75x | 6.5 | 2026-12-20T12:16:52.658418+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | AERO/USD | 0.421 | 22.553 | 34.227 | +1.45% | -0.78% | 0.22x | 16.6 | 2026-12-20T12:16:52.658418+00:00 | Not calibrated | WEAK 11/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 80.668 | 29.955 | +0.54% | 0.52x |
| 2 | BASED/USD | 67.816 | 0.06234 | +2.75% | 0.67x |
| 3 | USELESS/USD | 67.214 | 0.12373 | +0.00% | 0.56x |
| 4 | ALGO/USD | 64.622 | 0.10846 | -0.61% | 0.29x |
| 5 | NIGHT/USD | 49.927 | 0.03971 | +1.12% | 1.40x |
| 6 | PIEVERSE/USD | 44.675 | 3.6968 | +0.91% | 5.23x |
| 7 | LINK/USD | 43.615 | 7.93451 | +0.12% | 0.12x |
| 8 | EIGEN/USD | 42.265 | 0.087 | +1.05% | 1.26x |
| 9 | PEARL/USD | 41.742 | 1.4859 | -0.11% | 2.48x |
| 10 | AERO/USD | 34.227 | 0.421 | -0.78% | 0.22x |
| 11 | PONS/USD | 29.561 | 0.1542 | -0.06% | 0.75x |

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

- Persisted scans: 4780; predictions: 47007; observations: 2888286.
- Matured sampled outcomes across 1/6/24/48h: 138813; gap abstentions: 45707. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50623204718 · **Generation:** 4780 · **Legacy run:** 50623204718
**Main quote time:** 2026-12-20T12:16:57.554026+00:00 · **Legacy report time:** 2026-12-20T12:17:31.715853+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.955 | 78.55 | +0.54% | 0.52x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 2 | BASED/USD | 0.06234 | 78.28 | +2.75% | 0.67x | MODERATE 64/100 | EXTREME 88/100 | Do nothing |
| 3 | PIEVERSE/USD ⭐ | 3.6968 | 64.22 | +0.91% | 5.23x | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 4 | USELESS/USD | 0.12373 | 62.85 | +0.00% | 0.56x | WEAK 41/100 | EXTREME 87/100 | Do nothing |
| 5 | NIGHT/USD ⭐ | 0.03971 | 59.55 | +1.12% | 1.40x | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | PEARL/USD | 1.4859 | 55.95 | -0.11% | 2.48x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 7 | ALGO/USD | 0.10846 | 54.41 | -0.61% | 0.29x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | EIGEN/USD ⭐ | 0.087 | 50.10 | +1.05% | 1.26x | MODERATE 60/100 | VERY_HIGH 72/100 | Watch |
| 9 | LINK/USD | 7.93451 | 35.35 | +0.12% | 0.12x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 10 | PONS/USD | 0.1542 | 26.79 | -0.06% | 0.75x | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | AERO/USD | 0.421 | 22.55 | -0.78% | 0.22x | WEAK 11/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.05019 | 79.55 | +0.34% | 1.27x | 5604 | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | EIGEN/USD ⭐ | 0.0879 | 76.03 | +1.05% | 1.26x | 3337 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 3 | PIEVERSE/USD ⭐ | 3.6854 | 64.99 | +0.91% | 5.23x | 3388 | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 4 | NIGHT/USD ⭐ | 0.03968 | 62.71 | +1.12% | 1.40x | 12984 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, NIGHT/USD, EIGEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
