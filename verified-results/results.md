# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T04:00:35.060367+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47605582473
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 46c739dd7fd1682f9db9c4933472bfa1dd1482d3 (atomic ledger/results publication)
**Ledger generation:** 3196 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1390.94 | 79.919 | 88.201 | +4.75% | -0.48% | 0.41x | 0.1 | 2026-12-06T04:00:28.377983+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | SOL/USD | 59.13 | 79.616 | 86.091 | +4.56% | -0.35% | 0.53x | 1.7 | 2026-12-06T04:00:28.377983+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | HYPE/USD | 60.87 | 76.377 | 79.685 | +3.64% | -0.49% | 0.91x | 1.6 | 2026-12-06T04:00:28.377983+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 4 | BNB/USD | 438.49 | 71.957 | 73.540 | +3.23% | -0.50% | 1.09x | 1.8 | 2026-12-06T04:00:28.377983+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XMR/USD | 257.11 | 68.313 | 76.248 | +3.87% | +0.01% | 0.20x | 11.7 | 2026-12-06T04:00:28.377983+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | DRV/USD | 0.34809 | 66.243 | 72.492 | +5.62% | +0.14% | 0.31x | 10.4 | 2026-12-06T04:00:28.377983+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XBT/USD | 44107.8 | 66.172 | 72.559 | +2.51% | -0.31% | 0.52x | 0.0 | 2026-12-06T04:00:28.377983+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | LTC/USD | 33.08 | 65.727 | 71.727 | +2.61% | -0.24% | 0.52x | 3.0 | 2026-12-06T04:00:28.377983+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | TAO/USD | 147.6658 | 63.004 | 66.927 | +2.46% | -0.32% | 0.77x | 10.5 | 2026-12-06T04:00:28.377983+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | LINK/USD | 7.43409 | 62.164 | 68.790 | +2.24% | -0.38% | 0.53x | 3.8 | 2026-12-06T04:00:28.377983+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | UNI/USD | 3.8198 | 58.958 | 66.925 | +2.00% | -0.25% | 0.33x | 4.2 | 2026-12-06T04:00:28.377983+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0453203 | 57.774 | 65.657 | +1.86% | -0.47% | 0.44x | 4.8 | 2026-12-06T04:00:28.377983+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 88.201 | 1390.94 | -0.48% | 0.41x |
| 2 | SOL/USD | 86.091 | 59.13 | -0.35% | 0.53x |
| 3 | HYPE/USD | 79.685 | 60.87 | -0.49% | 0.91x |
| 4 | XMR/USD | 76.248 | 257.11 | +0.01% | 0.20x |
| 5 | BNB/USD | 73.540 | 438.49 | -0.50% | 1.09x |
| 6 | XBT/USD | 72.559 | 44107.8 | -0.31% | 0.52x |
| 7 | DRV/USD | 72.492 | 0.34809 | +0.14% | 0.31x |
| 8 | LTC/USD | 71.727 | 33.08 | -0.24% | 0.52x |
| 9 | LINK/USD | 68.790 | 7.43409 | -0.38% | 0.53x |
| 10 | TAO/USD | 66.927 | 147.6658 | -0.32% | 0.77x |
| 11 | UNI/USD | 66.925 | 3.8198 | -0.25% | 0.33x |
| 12 | XDG/USD | 65.657 | 0.0453203 | -0.47% | 0.44x |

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

- Persisted scans: 3196; predictions: 29313; observations: 1938318.
- Matured sampled outcomes across 1/6/24/48h: 81967; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 476 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47605582473 · **Generation:** 3196 · **Legacy run:** 47605582473
**Main quote time:** 2026-12-06T04:00:35.060367+00:00 · **Legacy report time:** 2026-12-06T04:01:04.179515+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1390.94 | 79.92 | -0.48% | 0.41x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 2 | SOL/USD | 59.13 | 79.62 | -0.35% | 0.53x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 3 | HYPE/USD | 60.87 | 76.38 | -0.49% | 0.91x | WEAK 43/100 | HIGH 68/100 | Watch |
| 4 | BNB/USD | 438.49 | 71.96 | -0.50% | 1.09x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 5 | XMR/USD | 257.11 | 68.31 | +0.01% | 0.20x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 6 | DRV/USD | 0.34809 | 66.24 | +0.14% | 0.31x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 7 | XBT/USD | 44107.8 | 66.17 | -0.31% | 0.52x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | LTC/USD | 33.08 | 65.73 | -0.24% | 0.52x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 9 | TAO/USD | 147.6658 | 63.00 | -0.32% | 0.77x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | LINK/USD | 7.43409 | 62.16 | -0.38% | 0.53x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 11 | UNI/USD | 3.8198 | 58.96 | -0.25% | 0.33x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XDG/USD | 0.0453203 | 57.77 | -0.47% | 0.44x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.00044534 | 86.33 | +4.12% | 2.68x | 8062 | STRONG 88/100 | VERY_HIGH 82/100 | Watch |
| 2 | PEAQ/USD | 0.01996 | 72.93 | +0.45% | 1.26x | 5232 | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
