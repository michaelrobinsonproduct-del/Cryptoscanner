# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T18:17:27.863326+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50521664439
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** be3aad81f9b9526689540de75806489ffa042671 (atomic ledger/results publication)
**Ledger generation:** 4705 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1258 | 94.269 | 75.276 | +4.57% | +0.80% | 3.46x | 8.0 | 2026-12-19T18:17:21.838108+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 178.5231 | 93.822 | 96.562 | +8.71% | -0.17% | 0.81x | 6.9 | 2026-12-19T18:17:21.838108+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 3 | WLD/USD | 0.2619 | 92.614 | 81.403 | +11.64% | +0.39% | 1.93x | 11.5 | 2026-12-19T18:17:21.838108+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | NIGHT/USD | 0.03829 | 83.179 | 89.908 | +6.72% | -0.31% | 0.48x | 2.6 | 2026-12-19T18:17:21.838108+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SOL/USD | 59.55 | 77.919 | 76.729 | +3.22% | -0.03% | 1.14x | 1.7 | 2026-12-19T18:17:21.838108+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XMR/USD | 371.49 | 77.510 | 77.801 | +3.78% | -0.74% | 1.34x | 7.3 | 2026-12-19T18:17:21.838108+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LTC/USD | 43.1 | 75.808 | 75.956 | +3.16% | +0.05% | 0.96x | 2.3 | 2026-12-19T18:17:21.838108+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PROS/USD | 0.592 | 72.512 | 73.939 | +10.86% | -0.22% | 0.97x | 5.1 | 2026-12-19T18:17:21.838108+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.002876 | 70.922 | 75.800 | +4.85% | +0.07% | 0.48x | 7.0 | 2026-12-19T18:17:21.838108+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PEPE/USD | 4.093e-06 | 68.208 | 77.462 | +3.38% | -0.10% | 0.12x | 2.4 | 2026-12-19T18:17:21.838108+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XRP/USD | 0.78645 | 66.233 | 69.844 | +2.13% | -0.28% | 0.78x | 0.1 | 2026-12-19T18:17:21.838108+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XBT/USD | 46722.2 | 62.194 | 70.645 | +2.24% | -0.21% | 0.26x | 0.0 | 2026-12-19T18:17:21.838108+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.562 | 178.5231 | -0.17% | 0.81x |
| 2 | NIGHT/USD | 89.908 | 0.03829 | -0.31% | 0.48x |
| 3 | WLD/USD | 81.403 | 0.2619 | +0.39% | 1.93x |
| 4 | XMR/USD | 77.801 | 371.49 | -0.74% | 1.34x |
| 5 | PEPE/USD | 77.462 | 4.093e-06 | -0.10% | 0.12x |
| 6 | SOL/USD | 76.729 | 59.55 | -0.03% | 1.14x |
| 7 | LTC/USD | 75.956 | 43.1 | +0.05% | 0.96x |
| 8 | PUMP/USD | 75.800 | 0.002876 | +0.07% | 0.48x |
| 9 | ENA/USD | 75.276 | 0.1258 | +0.80% | 3.46x |
| 10 | PROS/USD | 73.939 | 0.592 | -0.22% | 0.97x |
| 11 | XBT/USD | 70.645 | 46722.2 | -0.21% | 0.26x |
| 12 | XRP/USD | 69.844 | 0.78645 | -0.28% | 0.78x |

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

- Persisted scans: 4705; predictions: 46324; observations: 2843121.
- Matured sampled outcomes across 1/6/24/48h: 136594; gap abstentions: 44726. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50521664439 · **Generation:** 4705 · **Legacy run:** 50521664439
**Main quote time:** 2026-12-19T18:17:27.863326+00:00 · **Legacy report time:** 2026-12-19T18:18:05.728842+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1258 | 94.27 | +0.80% | 3.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 178.5231 | 93.82 | -0.17% | 0.81x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 3 | WLD/USD ⭐ | 0.2619 | 92.61 | +0.39% | 1.93x | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 4 | NIGHT/USD | 0.03829 | 83.18 | -0.31% | 0.48x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 5 | SOL/USD | 59.55 | 77.92 | -0.03% | 1.14x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 6 | XMR/USD | 371.49 | 77.51 | -0.74% | 1.34x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 7 | LTC/USD | 43.1 | 75.81 | +0.05% | 0.96x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 8 | PROS/USD | 0.592 | 72.51 | -0.22% | 0.97x | WEAK 41/100 | VERY_HIGH 80/100 | Watch |
| 9 | PUMP/USD | 0.002876 | 70.92 | +0.07% | 0.48x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 10 | PEPE/USD | 4.093e-06 | 68.21 | -0.10% | 0.12x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 11 | XRP/USD | 0.78645 | 66.23 | -0.28% | 0.78x | WEAK 38/100 | HIGH 68/100 | Watch |
| 12 | XBT/USD | 46722.2 | 62.19 | -0.21% | 0.26x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1255 | 90.71 | +0.80% | 3.46x | 5895 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | WLD/USD ⭐ | 0.2619 | 82.15 | +0.39% | 1.93x | 11189 | STRONG 91/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ENA/USD, WLD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
