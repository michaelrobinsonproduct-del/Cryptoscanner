# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T09:57:45.009470+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52495541120
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** be5168c9bd1f0d43f2686460cb7151ca302d72f5 (atomic ledger/results publication)
**Ledger generation:** 5786 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09518 | 124.289 | 84.289 | +7.55% | +5.39% | 5.33x | 10.5 | 2026-12-29T09:57:38.703748+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | VVV/USD | 38.135 | 92.382 | 80.481 | +3.86% | +0.86% | 1.76x | 3.1 | 2026-12-29T09:57:38.703748+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | AKE/USD | 0.00040366 | 75.901 | 65.161 | +8.57% | +0.33% | 1.91x | 23.8 | 2026-12-29T09:57:38.703748+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | GRASS/USD | 0.318 | 67.295 | 70.843 | +8.05% | +0.51% | 0.39x | 12.6 | 2026-12-29T09:57:38.703748+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | ZEREBRO/USD | 0.02284 | 66.889 | 60.411 | +9.33% | +0.97% | 1.16x | 30.8 | 2026-12-29T09:57:38.703748+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | SUI/USD | 0.5575 | 62.514 | 53.136 | +0.27% | -0.11% | 1.99x | 1.8 | 2026-12-29T09:57:38.703748+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003248 | 61.187 | 46.341 | +2.43% | -0.03% | 3.03x | 6.2 | 2026-12-29T09:57:38.703748+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 8 | KMNO/USD | 0.01902 | 60.665 | 71.055 | +8.25% | -0.68% | 0.30x | 10.5 | 2026-12-29T09:57:38.703748+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | LTC/USD | 39.97 | 59.172 | 56.385 | +0.38% | +0.10% | 1.23x | 2.5 | 2026-12-29T09:57:38.703748+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.04578 | 56.858 | 42.294 | +0.75% | -0.09% | 5.63x | 4.4 | 2026-12-29T09:57:38.703748+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.2283 | 55.300 | 60.218 | +1.00% | -0.01% | 0.51x | 3.6 | 2026-12-29T09:57:38.703748+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | INJ/USD | 5.015 | 50.774 | 35.175 | +0.34% | +0.12% | 5.69x | 4.0 | 2026-12-29T09:57:38.703748+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 84.289 | 0.09518 | +5.39% | 5.33x |
| 2 | VVV/USD | 80.481 | 38.135 | +0.86% | 1.76x |
| 3 | KMNO/USD | 71.055 | 0.01902 | -0.68% | 0.30x |
| 4 | GRASS/USD | 70.843 | 0.318 | +0.51% | 0.39x |
| 5 | AKE/USD | 65.161 | 0.00040366 | +0.33% | 1.91x |
| 6 | ZEREBRO/USD | 60.411 | 0.02284 | +0.97% | 1.16x |
| 7 | NEAR/USD | 60.218 | 2.2283 | -0.01% | 0.51x |
| 8 | LTC/USD | 56.385 | 39.97 | +0.10% | 1.23x |
| 9 | SUI/USD | 53.136 | 0.5575 | -0.11% | 1.99x |
| 10 | PENGU/USD | 46.341 | 0.003248 | -0.03% | 3.03x |
| 11 | HBAR/USD | 42.294 | 0.04578 | -0.09% | 5.63x |
| 12 | INJ/USD | 35.175 | 5.015 | +0.12% | 5.69x |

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

- Persisted scans: 5786; predictions: 55524; observations: 3494150.
- Matured sampled outcomes across 1/6/24/48h: 169039; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52495541120 · **Generation:** 5786 · **Legacy run:** 52495541120
**Main quote time:** 2026-12-29T09:57:45.009470+00:00 · **Legacy report time:** 2026-12-29T09:58:19.910103+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09518 | 124.29 | +5.39% | 5.33x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | VVV/USD ⭐ | 38.135 | 92.38 | +0.86% | 1.76x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AKE/USD ⭐ | 0.00040366 | 75.90 | +0.33% | 1.91x | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 4 | GRASS/USD | 0.318 | 67.30 | +0.51% | 0.39x | MODERATE 59/100 | VERY_HIGH 81/100 | Watch |
| 5 | ZEREBRO/USD ⭐ | 0.02284 | 66.89 | +0.97% | 1.16x | MODERATE 68/100 | EXTREME 86/100 | Do nothing |
| 6 | SUI/USD | 0.5575 | 62.51 | -0.11% | 1.99x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | PENGU/USD | 0.003248 | 61.19 | -0.03% | 3.03x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 8 | KMNO/USD | 0.01902 | 60.66 | -0.68% | 0.30x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 9 | LTC/USD | 39.97 | 59.17 | +0.10% | 1.23x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 10 | HBAR/USD | 0.04578 | 56.86 | -0.09% | 5.63x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 11 | NEAR/USD | 2.2283 | 55.30 | -0.01% | 0.51x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | INJ/USD | 5.015 | 50.77 | +0.12% | 5.69x | STRONG 70/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09554 | 95.10 | +5.39% | 5.33x | 11572 | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 38.214 | 90.62 | +0.86% | 1.76x | 15950 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AKE/USD ⭐ | 0.00040366 | 75.87 | +0.33% | 1.91x | 6109 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 4 | ZEREBRO/USD ⭐ | 0.02285 | 61.17 | +0.97% | 1.16x | 1095 | MODERATE 66/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** CC/USD, VVV/USD, AKE/USD, ZEREBRO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
