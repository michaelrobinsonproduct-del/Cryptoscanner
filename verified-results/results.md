# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T18:58:04.252851+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52590602086
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b006bf64064a86dbb70e27eb13af6dd30b4ab8c7 (atomic ledger/results publication)
**Ledger generation:** 5839 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 852.32 | 103.985 | 85.176 | +4.32% | +0.76% | 3.17x | 0.1 | 2026-12-29T18:57:57.205306+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.11284 | 84.118 | 91.034 | +5.84% | -0.04% | 0.33x | 9.7 | 2026-12-29T18:57:57.205306+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | STRK/USD | 0.06003 | 77.438 | 87.987 | +10.15% | -0.60% | 0.24x | 5.0 | 2026-12-29T18:57:57.205306+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ZRX/USD | 0.06621 | 71.704 | 68.604 | +9.17% | +0.03% | 1.29x | 18.2 | 2026-12-29T18:57:57.205306+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.2712 | 71.005 | 72.760 | +2.95% | +0.80% | 0.42x | 5.7 | 2026-12-29T18:57:57.205306+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.003281 | 69.653 | 61.220 | +3.47% | +1.05% | 1.32x | 6.1 | 2026-12-29T18:57:57.205306+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 7 | GENIUS/USD | 0.2051 | 66.616 | 66.100 | +8.35% | +0.29% | 0.91x | 19.6 | 2026-12-29T18:57:57.205306+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | CC/USD | 0.09009 | 55.881 | 57.078 | +1.80% | -0.58% | 1.17x | 2.2 | 2026-12-29T18:57:57.205306+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 9 | FIGHT/USD | 0.02142 | 48.794 | 58.200 | +11.45% | -1.34% | 0.73x | 42.3 | 2026-12-29T18:57:57.205306+00:00 | Not calibrated | WEAK 14/100 | EXTREME 100/100 | Do nothing | WATCH |
| 10 | PEARL/USD | 1.3934 | 44.795 | 52.772 | +2.61% | -0.19% | 0.30x | 4.3 | 2026-12-29T18:57:57.205306+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.286406 | 41.084 | 41.294 | +0.74% | +0.16% | 0.90x | 2.5 | 2026-12-29T18:57:57.205306+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.034 | 0.11284 | -0.04% | 0.33x |
| 2 | STRK/USD | 87.987 | 0.06003 | -0.60% | 0.24x |
| 3 | ZEC/USD | 85.176 | 852.32 | +0.76% | 3.17x |
| 4 | NEAR/USD | 72.760 | 2.2712 | +0.80% | 0.42x |
| 5 | ZRX/USD | 68.604 | 0.06621 | +0.03% | 1.29x |
| 6 | GENIUS/USD | 66.100 | 0.2051 | +0.29% | 0.91x |
| 7 | PENGU/USD | 61.220 | 0.003281 | +1.05% | 1.32x |
| 8 | FIGHT/USD | 58.200 | 0.02142 | -1.34% | 0.73x |
| 9 | CC/USD | 57.078 | 0.09009 | -0.58% | 1.17x |
| 10 | PEARL/USD | 52.772 | 1.3934 | -0.19% | 0.30x |
| 11 | TRX/USD | 41.294 | 0.286406 | +0.16% | 0.90x |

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

- Persisted scans: 5839; predictions: 56138; observations: 3526204.
- Matured sampled outcomes across 1/6/24/48h: 170913; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52590602086 · **Generation:** 5839 · **Legacy run:** 52590602086
**Main quote time:** 2026-12-29T18:58:04.252851+00:00 · **Legacy report time:** 2026-12-29T18:58:33.015682+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 852.32 | 103.98 | +0.76% | 3.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD | 0.11284 | 84.12 | -0.04% | 0.33x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 3 | STRK/USD | 0.06003 | 77.44 | -0.60% | 0.24x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 4 | ZRX/USD | 0.06621 | 71.70 | +0.03% | 1.29x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 5 | NEAR/USD | 2.2712 | 71.01 | +0.80% | 0.42x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | PENGU/USD ⭐ | 0.003281 | 69.65 | +1.05% | 1.32x | STRONG 90/100 | HIGH 55/100 | Watch |
| 7 | GENIUS/USD | 0.2051 | 66.62 | +0.29% | 0.91x | MODERATE 58/100 | VERY_HIGH 80/100 | Watch |
| 8 | CC/USD | 0.09009 | 55.88 | -0.58% | 1.17x | WEAK 38/100 | HIGH 68/100 | Watch |
| 9 | FIGHT/USD | 0.02142 | 48.79 | -1.34% | 0.73x | WEAK 14/100 | EXTREME 100/100 | Do nothing |
| 10 | PEARL/USD | 1.3934 | 44.79 | -0.19% | 0.30x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TRX/USD | 0.286406 | 41.08 | +0.16% | 0.90x | WEAK 41/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 852.17 | 100.00 | +0.76% | 3.17x | 42274 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | GRASS/USD | 0.3355 | 80.51 | +0.54% | 2.61x | 2599 | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 3 | PENGU/USD ⭐ | 0.00328 | 73.66 | +1.05% | 1.32x | 6878 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
