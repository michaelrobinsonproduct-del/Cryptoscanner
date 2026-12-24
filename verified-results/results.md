# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T19:20:32.513874+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51650894404
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 371006d83e2d923d014d2d29cd2ca083cd1bc777 (atomic ledger/results publication)
**Ledger generation:** 5304 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 753.08 | 99.123 | 93.344 | +5.81% | +0.05% | 1.55x | 4.6 | 2026-12-24T19:20:26.602811+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002996 | 81.796 | 86.771 | +7.31% | +0.20% | 0.40x | 10.0 | 2026-12-24T19:20:26.602811+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | VIRTUAL/USD | 0.326 | 79.146 | 64.758 | +5.16% | -0.12% | 4.17x | 12.3 | 2026-12-24T19:20:26.602811+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | XBT/USD | 48394.6 | 69.388 | 75.690 | +2.96% | -0.26% | 0.50x | 0.0 | 2026-12-24T19:20:26.602811+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | BABY/USD | 0.00504 | 69.026 | 73.316 | +8.62% | +0.24% | 0.45x | 8.0 | 2026-12-24T19:20:26.602811+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | XRP/USD | 0.7989 | 68.724 | 76.766 | +3.18% | -0.31% | 0.35x | 1.0 | 2026-12-24T19:20:26.602811+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | VVV/USD | 33.1 | 61.572 | 65.894 | +2.16% | -0.14% | 0.64x | 8.5 | 2026-12-24T19:20:26.602811+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | CC/USD | 0.08232 | 61.558 | 63.748 | +4.20% | -0.02% | 0.79x | 1.2 | 2026-12-24T19:20:26.602811+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.11105 | 59.593 | 62.521 | +2.03% | -0.31% | 0.86x | 5.4 | 2026-12-24T19:20:26.602811+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SOL/USD | 59.9 | 56.154 | 62.086 | +1.25% | -0.18% | 0.50x | 3.3 | 2026-12-24T19:20:26.602811+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | HYPE/USD | 68.45 | 55.485 | 56.828 | +0.47% | -0.04% | 0.89x | 2.9 | 2026-12-24T19:20:26.602811+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | ETH/USD | 1535.9 | 52.065 | 60.179 | +0.74% | -0.37% | 0.37x | 0.1 | 2026-12-24T19:20:26.602811+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 93.344 | 753.08 | +0.05% | 1.55x |
| 2 | PUMP/USD | 86.771 | 0.002996 | +0.20% | 0.40x |
| 3 | XRP/USD | 76.766 | 0.7989 | -0.31% | 0.35x |
| 4 | XBT/USD | 75.690 | 48394.6 | -0.26% | 0.50x |
| 5 | BABY/USD | 73.316 | 0.00504 | +0.24% | 0.45x |
| 6 | VVV/USD | 65.894 | 33.1 | -0.14% | 0.64x |
| 7 | VIRTUAL/USD | 64.758 | 0.326 | -0.12% | 4.17x |
| 8 | CC/USD | 63.748 | 0.08232 | -0.02% | 0.79x |
| 9 | ALGO/USD | 62.521 | 0.11105 | -0.31% | 0.86x |
| 10 | SOL/USD | 62.086 | 59.9 | -0.18% | 0.50x |
| 11 | ETH/USD | 60.179 | 1535.9 | -0.37% | 0.37x |
| 12 | HYPE/USD | 56.828 | 68.45 | -0.04% | 0.89x |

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

- Persisted scans: 5304; predictions: 51390; observations: 3203124.
- Matured sampled outcomes across 1/6/24/48h: 152198; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1124 (sampled only; not a success-rate estimate).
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

**Writer:** 51650894404 · **Generation:** 5304 · **Legacy run:** 51650894404
**Main quote time:** 2026-12-24T19:20:32.513874+00:00 · **Legacy report time:** 2026-12-24T19:20:53.376229+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 753.08 | 99.12 | +0.05% | 1.55x | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD | 0.002996 | 81.80 | +0.20% | 0.40x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 3 | VIRTUAL/USD | 0.326 | 79.15 | -0.12% | 4.17x | MODERATE 65/100 | VERY_HIGH 72/100 | Watch |
| 4 | XBT/USD | 48394.6 | 69.39 | -0.26% | 0.50x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | BABY/USD | 0.00504 | 69.03 | +0.24% | 0.45x | MODERATE 65/100 | VERY_HIGH 75/100 | Watch |
| 6 | XRP/USD | 0.7989 | 68.72 | -0.31% | 0.35x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 7 | VVV/USD | 33.1 | 61.57 | -0.14% | 0.64x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | CC/USD | 0.08232 | 61.56 | -0.02% | 0.79x | WEAK 36/100 | VERY_HIGH 73/100 | Watch |
| 9 | ALGO/USD | 0.11105 | 59.59 | -0.31% | 0.86x | WEAK 35/100 | HIGH 68/100 | Watch |
| 10 | SOL/USD | 59.9 | 56.15 | -0.18% | 0.50x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | HYPE/USD | 68.45 | 55.48 | -0.04% | 0.89x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 12 | ETH/USD | 1535.9 | 52.06 | -0.37% | 0.37x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
