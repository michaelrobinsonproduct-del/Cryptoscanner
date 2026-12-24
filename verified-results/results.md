# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T04:26:03.109834+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51508046411
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 217ecd7ba2cd9559db809b8bb8116931d8ebe318 (atomic ledger/results publication)
**Ledger generation:** 5234 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0500182 | 66.914 | 58.574 | +0.56% | +0.20% | 1.73x | 0.7 | 2026-12-24T04:25:55.733603+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.08038 | 62.024 | 45.902 | +1.75% | +0.22% | 2.81x | 3.7 | 2026-12-24T04:25:55.733603+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 3 | XRP/USD | 0.78008 | 61.376 | 59.996 | +0.75% | +0.40% | 0.94x | 0.5 | 2026-12-24T04:25:55.733603+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 4 | TAO/USD | 170.5841 | 55.204 | 61.490 | +1.08% | +0.01% | 0.37x | 2.1 | 2026-12-24T04:25:55.733603+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 47156 | 53.482 | 57.244 | +0.32% | +0.17% | 0.54x | 0.0 | 2026-12-24T04:25:55.733603+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | HYPE/USD | 68.42 | 52.731 | 56.520 | +0.43% | +0.28% | 0.48x | 2.9 | 2026-12-24T04:25:55.733603+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1530.44 | 51.796 | 57.672 | +0.39% | +0.24% | 0.29x | 0.1 | 2026-12-24T04:25:55.733603+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ONDO/USD | 0.16559 | 45.389 | 53.061 | +2.48% | +0.18% | 0.14x | 6.6 | 2026-12-24T04:25:55.733603+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRX/USD | 0.28518 | 43.036 | 41.760 | +0.30% | +0.02% | 1.12x | 0.8 | 2026-12-24T04:25:55.733603+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XTEN/USD | 0.1742 | 42.314 | 44.570 | +3.63% | -0.23% | 0.89x | 23.0 | 2026-12-24T04:25:55.733603+00:00 | Not calibrated | WEAK 16/100 | EXTREME 92/100 | Do nothing | WATCH |
| 11 | PAXG/USD | 3613.19 | 41.933 | 39.173 | +0.56% | +0.17% | 1.19x | 0.0 | 2026-12-24T04:25:55.733603+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 12 | UNI/USD | 4.391 | 31.539 | 38.243 | +0.75% | +0.14% | 0.26x | 5.0 | 2026-12-24T04:25:55.733603+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 61.490 | 170.5841 | +0.01% | 0.37x |
| 2 | XRP/USD | 59.996 | 0.78008 | +0.40% | 0.94x |
| 3 | XDG/USD | 58.574 | 0.0500182 | +0.20% | 1.73x |
| 4 | ETH/USD | 57.672 | 1530.44 | +0.24% | 0.29x |
| 5 | XBT/USD | 57.244 | 47156 | +0.17% | 0.54x |
| 6 | HYPE/USD | 56.520 | 68.42 | +0.28% | 0.48x |
| 7 | ONDO/USD | 53.061 | 0.16559 | +0.18% | 0.14x |
| 8 | CC/USD | 45.902 | 0.08038 | +0.22% | 2.81x |
| 9 | XTEN/USD | 44.570 | 0.1742 | -0.23% | 0.89x |
| 10 | TRX/USD | 41.760 | 0.28518 | +0.02% | 1.12x |
| 11 | PAXG/USD | 39.173 | 3613.19 | +0.17% | 1.19x |
| 12 | UNI/USD | 38.243 | 4.391 | +0.14% | 0.26x |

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

- Persisted scans: 5234; predictions: 50550; observations: 3160915.
- Matured sampled outcomes across 1/6/24/48h: 149237; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1083 (sampled only; not a success-rate estimate).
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

**Writer:** 51508046411 · **Generation:** 5234 · **Legacy run:** 51508046411
**Main quote time:** 2026-12-24T04:26:03.109834+00:00 · **Legacy report time:** 2026-12-24T04:26:47.273100+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0500182 | 66.91 | +0.20% | 1.73x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08038 | 62.02 | +0.22% | 2.81x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 3 | XRP/USD | 0.78008 | 61.38 | +0.40% | 0.94x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 4 | TAO/USD | 170.5841 | 55.20 | +0.01% | 0.37x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD | 47156 | 53.48 | +0.17% | 0.54x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | HYPE/USD | 68.42 | 52.73 | +0.28% | 0.48x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1530.44 | 51.80 | +0.24% | 0.29x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | ONDO/USD | 0.16559 | 45.39 | +0.18% | 0.14x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRX/USD | 0.28518 | 43.04 | +0.02% | 1.12x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 10 | XTEN/USD | 0.1742 | 42.31 | -0.23% | 0.89x | WEAK 16/100 | EXTREME 92/100 | Do nothing |
| 11 | PAXG/USD ⭐ | 3613.19 | 41.93 | +0.17% | 1.19x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 12 | UNI/USD | 4.391 | 31.54 | +0.14% | 0.26x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0499825 | 60.88 | +0.20% | 1.73x | 9751 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08038 | 59.25 | +0.22% | 2.81x | 5504 | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 3 | PAXG/USD ⭐ | 3613.19 | 43.82 | +0.17% | 1.19x | 2128 | MODERATE 57/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XDG/USD, CC/USD, PAXG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
