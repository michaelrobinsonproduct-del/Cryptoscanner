# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T15:05:51.317528+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48988650498
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9d8d77adcb7a001f5820b347a709f12f55e7be7c (atomic ledger/results publication)
**Ledger generation:** 3911 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 736.82 | 82.896 | 72.510 | +2.77% | -0.33% | 2.20x | 3.8 | 2026-12-12T15:05:43.318202+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.83471 | 80.927 | 74.754 | +8.68% | +1.04% | 1.10x | 29.9 | 2026-12-12T15:05:43.318202+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | TAO/USD | 149.0365 | 76.210 | 59.157 | +1.58% | +0.41% | 6.78x | 1.4 | 2026-12-12T15:05:43.318202+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 60.23 | 72.925 | 58.257 | +0.70% | -0.07% | 5.57x | 3.3 | 2026-12-12T15:05:43.318202+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 48148.5 | 67.497 | 73.123 | +2.59% | +0.00% | 0.43x | 0.0 | 2026-12-12T15:05:43.318202+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 39.63 | 67.406 | 70.039 | +2.51% | -0.25% | 0.86x | 5.0 | 2026-12-12T15:05:43.318202+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 7 | AVAX/USD | 5.788 | 63.627 | 52.484 | +1.90% | -0.77% | 34.66x | 3.5 | 2026-12-12T15:05:43.318202+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1474.39 | 61.682 | 67.330 | +1.77% | -0.06% | 0.47x | 0.1 | 2026-12-12T15:05:43.318202+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | FLR/USD | 0.004297 | 59.855 | 70.589 | +7.08% | -0.67% | 0.26x | 11.6 | 2026-12-12T15:05:43.318202+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | XRP/USD | 0.78536 | 59.389 | 64.555 | +1.46% | -0.25% | 0.61x | 1.3 | 2026-12-12T15:05:43.318202+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SOL/USD | 58.1 | 58.221 | 64.036 | +1.41% | -0.14% | 0.49x | 1.7 | 2026-12-12T15:05:43.318202+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BNB/USD | 452.66 | 54.652 | 45.850 | +1.60% | -0.12% | 1.94x | 4.4 | 2026-12-12T15:05:43.318202+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 74.754 | 0.83471 | +1.04% | 1.10x |
| 2 | XBT/USD | 73.123 | 48148.5 | +0.00% | 0.43x |
| 3 | ZEC/USD | 72.510 | 736.82 | -0.33% | 2.20x |
| 4 | FLR/USD | 70.589 | 0.004297 | -0.67% | 0.26x |
| 5 | LTC/USD | 70.039 | 39.63 | -0.25% | 0.86x |
| 6 | ETH/USD | 67.330 | 1474.39 | -0.06% | 0.47x |
| 7 | XRP/USD | 64.555 | 0.78536 | -0.25% | 0.61x |
| 8 | SOL/USD | 64.036 | 58.1 | -0.14% | 0.49x |
| 9 | TAO/USD | 59.157 | 149.0365 | +0.41% | 6.78x |
| 10 | HYPE/USD | 58.257 | 60.23 | -0.07% | 5.57x |
| 11 | AVAX/USD | 52.484 | 5.788 | -0.77% | 34.66x |
| 12 | BNB/USD | 45.850 | 452.66 | -0.12% | 1.94x |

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

- Persisted scans: 3911; predictions: 37169; observations: 2366796.
- Matured sampled outcomes across 1/6/24/48h: 107790; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 835 (sampled only; not a success-rate estimate).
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

**Writer:** 48988650498 · **Generation:** 3911 · **Legacy run:** 48988650498
**Main quote time:** 2026-12-12T15:05:51.317528+00:00 · **Legacy report time:** 2026-12-12T15:06:30.314814+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 736.82 | 82.90 | -0.33% | 2.20x | STRONG 71/100 | HIGH 61/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.83471 | 80.93 | +1.04% | 1.10x | STRONG 75/100 | VERY_HIGH 74/100 | Watch |
| 3 | TAO/USD | 149.0365 | 76.21 | +0.41% | 6.78x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD | 60.23 | 72.92 | -0.07% | 5.57x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 48148.5 | 67.50 | +0.00% | 0.43x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD | 39.63 | 67.41 | -0.25% | 0.86x | WEAK 39/100 | HIGH 68/100 | Watch |
| 7 | AVAX/USD | 5.788 | 63.63 | -0.77% | 34.66x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1474.39 | 61.68 | -0.06% | 0.47x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | FLR/USD | 0.004297 | 59.86 | -0.67% | 0.26x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 10 | XRP/USD | 0.78536 | 59.39 | -0.25% | 0.61x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | SOL/USD | 58.1 | 58.22 | -0.14% | 0.49x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BNB/USD | 452.66 | 54.65 | -0.12% | 1.94x | MODERATE 47/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.83925 | 82.37 | +1.04% | 1.10x | 37032 | STRONG 71/100 | VERY_HIGH 84/100 | Watch |
| 2 | PONS/USD | 0.1364 | 82.33 | +1.19% | 4.57x | 4489 | STRONG 81/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
