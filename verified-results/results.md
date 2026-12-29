# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T21:24:03.992404+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52616117173
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3e17eea9452743e97de52719408c8a143f1104d5 (atomic ledger/results publication)
**Ledger generation:** 5853 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 861.72 | 90.076 | 92.128 | +5.47% | +0.43% | 0.58x | 2.3 | 2026-12-29T21:23:58.416870+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11235 | 89.598 | 89.129 | +5.38% | -0.30% | 1.20x | 7.1 | 2026-12-29T21:23:58.416870+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ZAMA/USD | 0.03015 | 77.115 | 55.611 | +4.18% | +1.30% | 62.58x | 10.0 | 2026-12-29T21:23:58.416870+00:00 | Not calibrated | STRONG 94/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | STRK/USD | 0.05793 | 72.201 | 79.789 | +6.29% | -0.34% | 0.41x | 20.7 | 2026-12-29T21:23:58.416870+00:00 | Not calibrated | WEAK 31/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.103799 | 69.807 | 60.120 | +4.02% | +0.12% | 1.91x | 1.9 | 2026-12-29T21:23:58.416870+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 6 | FIGHT/USD | 0.02133 | 65.880 | 70.156 | +10.98% | +0.28% | 0.43x | 18.7 | 2026-12-29T21:23:58.416870+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4303 | 65.366 | 70.832 | +5.32% | -0.71% | 0.81x | 6.3 | 2026-12-29T21:23:58.416870+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2525 | 56.901 | 67.247 | +2.10% | -0.86% | 0.40x | 4.9 | 2026-12-29T21:23:58.416870+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PENGU/USD | 0.003198 | 40.736 | 41.925 | +0.85% | +0.85% | 0.46x | 9.4 | 2026-12-29T21:23:58.416870+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.286352 | 39.557 | 41.655 | +0.73% | -0.06% | 0.82x | 0.9 | 2026-12-29T21:23:58.416870+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | PONS/USD | 0.1187 | 30.983 | 33.242 | +0.94% | +0.34% | 0.61x | 8.4 | 2026-12-29T21:23:58.416870+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | AKT/USD | 0.35 | 27.656 | 28.510 | +0.43% | +0.49% | 0.67x | 11.4 | 2026-12-29T21:23:58.416870+00:00 | Not calibrated | WEAK 39/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 92.128 | 861.72 | +0.43% | 0.58x |
| 2 | ALGO/USD | 89.129 | 0.11235 | -0.30% | 1.20x |
| 3 | STRK/USD | 79.789 | 0.05793 | -0.34% | 0.41x |
| 4 | PEARL/USD | 70.832 | 1.4303 | -0.71% | 0.81x |
| 5 | FIGHT/USD | 70.156 | 0.02133 | +0.28% | 0.43x |
| 6 | NEAR/USD | 67.247 | 2.2525 | -0.86% | 0.40x |
| 7 | CAP/USD | 60.120 | 0.103799 | +0.12% | 1.91x |
| 8 | ZAMA/USD | 55.611 | 0.03015 | +1.30% | 62.58x |
| 9 | PENGU/USD | 41.925 | 0.003198 | +0.85% | 0.46x |
| 10 | TRX/USD | 41.655 | 0.286352 | -0.06% | 0.82x |
| 11 | PONS/USD | 33.242 | 0.1187 | +0.34% | 0.61x |
| 12 | AKT/USD | 28.510 | 0.35 | +0.49% | 0.67x |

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

- Persisted scans: 5853; predictions: 56299; observations: 3534666.
- Matured sampled outcomes across 1/6/24/48h: 171440; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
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

**Writer:** 52616117173 · **Generation:** 5853 · **Legacy run:** 52616117173
**Main quote time:** 2026-12-29T21:24:03.992404+00:00 · **Legacy report time:** 2026-12-29T21:24:47.704489+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 861.72 | 90.08 | +0.43% | 0.58x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 2 | ALGO/USD | 0.11235 | 89.60 | -0.30% | 1.20x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 3 | ZAMA/USD ⭐ | 0.03015 | 77.11 | +1.30% | 62.58x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | STRK/USD | 0.05793 | 72.20 | -0.34% | 0.41x | WEAK 31/100 | EXTREME 88/100 | Do nothing |
| 5 | CAP/USD ⭐ | 0.103799 | 69.81 | +0.12% | 1.91x | STRONG 80/100 | HIGH 60/100 | Watch |
| 6 | FIGHT/USD | 0.02133 | 65.88 | +0.28% | 0.43x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 7 | PEARL/USD | 1.4303 | 65.37 | -0.71% | 0.81x | WEAK 38/100 | HIGH 68/100 | Watch |
| 8 | NEAR/USD | 2.2525 | 56.90 | -0.86% | 0.40x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PENGU/USD | 0.003198 | 40.74 | +0.85% | 0.46x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.286352 | 39.56 | -0.06% | 0.82x | WEAK 25/100 | HIGH 68/100 | Do nothing |
| 11 | PONS/USD | 0.1187 | 30.98 | +0.34% | 0.61x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 12 | AKT/USD | 0.35 | 27.66 | +0.49% | 0.67x | WEAK 39/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZAMA/USD ⭐ | 0.03003 | 88.17 | +1.30% | 62.58x | 2633 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.103798 | 84.41 | +0.12% | 1.91x | 4858 | STRONG 87/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ZAMA/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
