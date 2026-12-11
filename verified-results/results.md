# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T09:34:49.216575+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48754565718
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 247b13381107cc4094e05cd41a3d5f2ae6eb0963 (atomic ledger/results publication)
**Ledger generation:** 3779 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.119168 | 82.031 | 63.699 | +1.60% | +0.67% | 5.95x | 1.1 | 2026-12-11T09:34:41.634225+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SENT/USD | 0.02479 | 75.401 | 74.389 | +6.81% | +0.92% | 0.64x | 3.2 | 2026-12-11T09:34:41.634225+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | GBP/USD | 1.29552 | 69.080 | 57.496 | +0.40% | +0.04% | 2.14x | 0.5 | 2026-12-11T09:34:41.634225+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CAP/USD | 0.10506 | 66.588 | 64.576 | +4.74% | +0.86% | 0.77x | 15.9 | 2026-12-11T09:34:41.634225+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1091 | 59.460 | 50.347 | +3.31% | +1.02% | 1.40x | 9.2 | 2026-12-11T09:34:41.634225+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 6 | XAUT/USD | 3705.6 | 58.823 | 44.120 | +1.33% | -0.06% | 11.47x | 0.3 | 2026-12-11T09:34:41.634225+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 7 | ADA/USD | 0.12468 | 58.122 | 41.892 | +0.32% | +0.25% | 7.55x | 3.9 | 2026-12-11T09:34:41.634225+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LTC/USD | 36.3 | 55.442 | 57.490 | +0.75% | +0.19% | 0.70x | 5.5 | 2026-12-11T09:34:41.634225+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRUST/USD | 0.07764 | 53.461 | 44.112 | +3.76% | +0.86% | 1.50x | 36.0 | 2026-12-11T09:34:41.634225+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | AKE/USD | 0.00055941 | 53.031 | 49.170 | +5.05% | +1.48% | 0.65x | 35.7 | 2026-12-11T09:34:41.634225+00:00 | Not calibrated | WEAK 42/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | POL/USD | 0.06162 | 51.911 | 34.624 | +0.80% | +0.46% | 10.31x | 6.5 | 2026-12-11T09:34:41.634225+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 12 | PAXG/USD | 3700.99 | 45.657 | 47.903 | +1.44% | +0.03% | 0.76x | 0.7 | 2026-12-11T09:34:41.634225+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 74.389 | 0.02479 | +0.92% | 0.64x |
| 2 | CAP/USD | 64.576 | 0.10506 | +0.86% | 0.77x |
| 3 | XLM/USD | 63.699 | 0.119168 | +0.67% | 5.95x |
| 4 | GBP/USD | 57.496 | 1.29552 | +0.04% | 2.14x |
| 5 | LTC/USD | 57.490 | 36.3 | +0.19% | 0.70x |
| 6 | PONS/USD | 50.347 | 0.1091 | +1.02% | 1.40x |
| 7 | AKE/USD | 49.170 | 0.00055941 | +1.48% | 0.65x |
| 8 | PAXG/USD | 47.903 | 3700.99 | +0.03% | 0.76x |
| 9 | XAUT/USD | 44.120 | 3705.6 | -0.06% | 11.47x |
| 10 | TRUST/USD | 44.112 | 0.07764 | +0.86% | 1.50x |
| 11 | ADA/USD | 41.892 | 0.12468 | +0.25% | 7.55x |
| 12 | POL/USD | 34.624 | 0.06162 | +0.46% | 10.31x |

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

- Persisted scans: 3779; predictions: 35599; observations: 2287626.
- Matured sampled outcomes across 1/6/24/48h: 101568; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 694 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48754565718 · **Generation:** 3779 · **Legacy run:** 48754565718
**Main quote time:** 2026-12-11T09:34:49.216575+00:00 · **Legacy report time:** 2026-12-11T09:35:23.165129+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.119168 | 82.03 | +0.67% | 5.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SENT/USD | 0.02479 | 75.40 | +0.92% | 0.64x | MODERATE 68/100 | VERY_HIGH 82/100 | Watch |
| 3 | GBP/USD | 1.29552 | 69.08 | +0.04% | 2.14x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | CAP/USD | 0.10506 | 66.59 | +0.86% | 0.77x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 5 | PONS/USD | 0.1091 | 59.46 | +1.02% | 1.40x | STRONG 75/100 | HIGH 60/100 | Watch |
| 6 | XAUT/USD | 3705.6 | 58.82 | -0.06% | 11.47x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 7 | ADA/USD | 0.12468 | 58.12 | +0.25% | 7.55x | STRONG 84/100 | HIGH 55/100 | Watch |
| 8 | LTC/USD | 36.3 | 55.44 | +0.19% | 0.70x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRUST/USD ⭐ | 0.07764 | 53.46 | +0.86% | 1.50x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 10 | AKE/USD | 0.00055941 | 53.03 | +1.48% | 0.65x | WEAK 42/100 | EXTREME 94/100 | Do nothing |
| 11 | POL/USD | 0.06162 | 51.91 | +0.46% | 10.31x | STRONG 81/100 | HIGH 60/100 | Watch |
| 12 | PAXG/USD | 3700.99 | 45.66 | +0.03% | 0.76x | WEAK 43/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.07764 | 86.55 | +3.56% | 3.87x | 3606 | STRONG 98/100 | VERY_HIGH 82/100 | Watch |
| 2 | AZTEC/USD | 0.009191 | 80.62 | +1.06% | 2.74x | 2671 | STRONG 85/100 | VERY_HIGH 79/100 | Watch |
| 3 | XLM/USD ⭐ | 0.119324 | 73.54 | +0.15% | 6.59x | 9360 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XLM/USD, TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
