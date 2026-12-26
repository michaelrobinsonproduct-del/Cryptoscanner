# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T13:13:59.719443+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51951733187
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1026a4e70e21de4af356c71a3748bd57de4f17fb (atomic ledger/results publication)
**Ledger generation:** 5476 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 178.2061 | 67.064 | 68.634 | +2.58% | +0.81% | 0.44x | 8.8 | 2026-12-26T13:13:55.409853+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | CC/USD | 0.09101 | 61.600 | 54.306 | +2.59% | +0.99% | 1.24x | 5.5 | 2026-12-26T13:13:55.409853+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 3 | FUN/USD | 0.00917 | 60.028 | 65.009 | +6.63% | +0.33% | 0.34x | 21.8 | 2026-12-26T13:13:55.409853+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | ZEC/USD | 814.01 | 58.273 | 55.551 | +0.39% | +0.51% | 1.01x | 4.3 | 2026-12-26T13:13:55.409853+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 5 | CAP/USD | 0.106742 | 55.101 | 51.862 | +1.87% | -0.22% | 1.43x | 0.8 | 2026-12-26T13:13:55.409853+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.70966 | 54.159 | 38.688 | +0.62% | +0.48% | 2.31x | 18.6 | 2026-12-26T13:13:55.409853+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 7 | VVV/USD | 32.755 | 34.314 | 39.644 | +0.96% | +0.31% | 0.31x | 3.4 | 2026-12-26T13:13:55.409853+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 68.634 | 178.2061 | +0.81% | 0.44x |
| 2 | FUN/USD | 65.009 | 0.00917 | +0.33% | 0.34x |
| 3 | ZEC/USD | 55.551 | 814.01 | +0.51% | 1.01x |
| 4 | CC/USD | 54.306 | 0.09101 | +0.99% | 1.24x |
| 5 | CAP/USD | 51.862 | 0.106742 | -0.22% | 1.43x |
| 6 | VVV/USD | 39.644 | 32.755 | +0.31% | 0.31x |
| 7 | DGAI/USD | 38.688 | 0.70966 | +0.48% | 2.31x |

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

- Persisted scans: 5476; predictions: 53048; observations: 3306837.
- Matured sampled outcomes across 1/6/24/48h: 159728; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51951733187 · **Generation:** 5476 · **Legacy run:** 51951733187
**Main quote time:** 2026-12-26T13:13:59.719443+00:00 · **Legacy report time:** 2026-12-26T13:14:30.893676+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 178.2061 | 67.06 | +0.81% | 0.44x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 2 | CC/USD ⭐ | 0.09101 | 61.60 | +0.99% | 1.24x | STRONG 76/100 | HIGH 62/100 | Watch |
| 3 | FUN/USD | 0.00917 | 60.03 | +0.33% | 0.34x | MODERATE 50/100 | EXTREME 94/100 | Do nothing |
| 4 | ZEC/USD ⭐ | 814.01 | 58.27 | +0.51% | 1.01x | STRONG 74/100 | HIGH 62/100 | Watch |
| 5 | CAP/USD | 0.106742 | 55.10 | -0.22% | 1.43x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 6 | DGAI/USD ⭐ | 0.70966 | 54.16 | +0.48% | 2.31x | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 7 | VVV/USD | 32.755 | 34.31 | +0.31% | 0.31x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09095 | 67.74 | +0.99% | 1.24x | 10384 | STRONG 79/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD ⭐ | 813.17 | 56.75 | +0.51% | 1.01x | 24337 | STRONG 73/100 | HIGH 62/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.70797 | 41.43 | +0.48% | 2.31x | 38961 | STRONG 71/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** CC/USD, ZEC/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
