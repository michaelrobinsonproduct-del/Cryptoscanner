# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T09:20:59.843368+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51553320081
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3c353cd528588204e8b0b622929be5fe398d16e7 (atomic ledger/results publication)
**Ledger generation:** 5258 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.9 | 84.144 | 82.237 | +4.63% | -0.14% | 1.26x | 10.3 | 2026-12-24T09:20:53.708951+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002953 | 80.088 | 79.661 | +5.77% | +1.16% | 0.46x | 6.8 | 2026-12-24T09:20:53.708951+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SOL/USD | 60.31 | 79.704 | 67.778 | +1.94% | +0.52% | 1.93x | 1.7 | 2026-12-24T09:20:53.708951+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ENA/USD | 0.1304 | 76.525 | 66.835 | +3.49% | +0.08% | 1.93x | 7.7 | 2026-12-24T09:20:53.708951+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1568.26 | 74.631 | 75.038 | +2.87% | +0.29% | 0.81x | 0.1 | 2026-12-24T09:20:53.708951+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 48118.4 | 70.217 | 71.576 | +2.37% | +0.32% | 0.70x | 0.0 | 2026-12-24T09:20:53.708951+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | INJ/USD | 5.279 | 69.909 | 69.459 | +5.66% | +0.65% | 0.72x | 7.6 | 2026-12-24T09:20:53.708951+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | XRP/USD | 0.79125 | 67.354 | 70.288 | +2.19% | +0.24% | 0.58x | 0.1 | 2026-12-24T09:20:53.708951+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03787 | 67.085 | 69.378 | +3.92% | +0.00% | 0.77x | 2.6 | 2026-12-24T09:20:53.708951+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 10 | HYPE/USD | 69.49 | 63.889 | 68.254 | +2.00% | -0.07% | 0.60x | 1.4 | 2026-12-24T09:20:53.708951+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ZEC/USD | 728.1 | 62.359 | 69.932 | +2.30% | -0.05% | 0.27x | 2.3 | 2026-12-24T09:20:53.708951+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | CC/USD | 0.08228 | 61.285 | 64.149 | +4.15% | +0.07% | 0.68x | 1.2 | 2026-12-24T09:20:53.708951+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 82.237 | 33.9 | -0.14% | 1.26x |
| 2 | PUMP/USD | 79.661 | 0.002953 | +1.16% | 0.46x |
| 3 | ETH/USD | 75.038 | 1568.26 | +0.29% | 0.81x |
| 4 | XBT/USD | 71.576 | 48118.4 | +0.32% | 0.70x |
| 5 | XRP/USD | 70.288 | 0.79125 | +0.24% | 0.58x |
| 6 | ZEC/USD | 69.932 | 728.1 | -0.05% | 0.27x |
| 7 | INJ/USD | 69.459 | 5.279 | +0.65% | 0.72x |
| 8 | NIGHT/USD | 69.378 | 0.03787 | +0.00% | 0.77x |
| 9 | HYPE/USD | 68.254 | 69.49 | -0.07% | 0.60x |
| 10 | SOL/USD | 67.778 | 60.31 | +0.52% | 1.93x |
| 11 | ENA/USD | 66.835 | 0.1304 | +0.08% | 1.93x |
| 12 | CC/USD | 64.149 | 0.08228 | +0.07% | 0.68x |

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

- Persisted scans: 5258; predictions: 50838; observations: 3175387.
- Matured sampled outcomes across 1/6/24/48h: 150157; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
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

**Writer:** 51553320081 · **Generation:** 5258 · **Legacy run:** 51553320081
**Main quote time:** 2026-12-24T09:20:59.843368+00:00 · **Legacy report time:** 2026-12-24T09:21:57.948331+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 33.9 | 84.14 | -0.14% | 1.26x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 2 | PUMP/USD | 0.002953 | 80.09 | +1.16% | 0.46x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 3 | SOL/USD | 60.31 | 79.70 | +0.52% | 1.93x | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 4 | ENA/USD ⭐ | 0.1304 | 76.53 | +0.08% | 1.93x | STRONG 83/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1568.26 | 74.63 | +0.29% | 0.81x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD | 48118.4 | 70.22 | +0.32% | 0.70x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | INJ/USD | 5.279 | 69.91 | +0.65% | 0.72x | MODERATE 65/100 | VERY_HIGH 75/100 | Watch |
| 8 | XRP/USD | 0.79125 | 67.35 | +0.24% | 0.58x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 9 | NIGHT/USD | 0.03787 | 67.08 | +0.00% | 0.77x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 10 | HYPE/USD | 69.49 | 63.89 | -0.07% | 0.60x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | ZEC/USD | 728.1 | 62.36 | -0.05% | 0.27x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | CC/USD | 0.08228 | 61.29 | +0.07% | 0.68x | MODERATE 51/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1306 | 79.51 | +0.08% | 1.93x | 5368 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
