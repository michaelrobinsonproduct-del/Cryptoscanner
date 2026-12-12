# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T23:45:29.060873+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49041348744
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4934f2350c850d36956c299af76f42c299465789 (atomic ledger/results publication)
**Ledger generation:** 3948 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39.61 | 83.292 | 69.677 | +2.46% | -0.28% | 4.03x | 5.0 | 2026-12-12T23:45:21.059188+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | QNT/USD | 122.27 | 78.146 | 88.391 | +7.38% | -0.96% | 0.45x | 5.7 | 2026-12-12T23:45:21.059188+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TNSR/USD | 0.01594 | 77.097 | 63.349 | +7.78% | -0.25% | 6.52x | 25.2 | 2026-12-12T23:45:21.059188+00:00 | Not calibrated | MODERATE 59/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | XMR/USD | 343.97 | 72.192 | 48.175 | +1.74% | +1.80% | 6.28x | 38.0 | 2026-12-12T23:45:21.059188+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Consider small entry | WATCH |
| 5 | DGAI/USD | 0.82853 | 69.661 | 68.597 | +7.88% | +0.49% | 0.86x | 41.7 | 2026-12-12T23:45:21.059188+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 6 | FLR/USD | 0.004278 | 66.334 | 70.858 | +6.60% | -0.44% | 0.77x | 11.7 | 2026-12-12T23:45:21.059188+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | XBT/USD | 47525 | 63.730 | 63.824 | +1.26% | -0.03% | 1.00x | 0.0 | 2026-12-12T23:45:21.059188+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ICNT/USD | 0.2812 | 62.650 | 67.965 | +11.59% | +0.57% | 0.18x | 17.8 | 2026-12-12T23:45:21.059188+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | TRX/USD | 0.272461 | 62.172 | 47.337 | +1.80% | -0.03% | 2.63x | 1.4 | 2026-12-12T23:45:21.059188+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 10 | SENT/USD | 0.026456 | 57.764 | 46.372 | +2.41% | +0.49% | 1.90x | 2.6 | 2026-12-12T23:45:21.059188+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 11 | ETH/USD | 1456.59 | 53.784 | 58.730 | +0.54% | +0.02% | 0.50x | 0.1 | 2026-12-12T23:45:21.059188+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XPL/USD | 0.02535 | 49.285 | 33.101 | +0.40% | +0.24% | 13.93x | 3.9 | 2026-12-12T23:45:21.059188+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 88.391 | 122.27 | -0.96% | 0.45x |
| 2 | FLR/USD | 70.858 | 0.004278 | -0.44% | 0.77x |
| 3 | LTC/USD | 69.677 | 39.61 | -0.28% | 4.03x |
| 4 | DGAI/USD | 68.597 | 0.82853 | +0.49% | 0.86x |
| 5 | ICNT/USD | 67.965 | 0.2812 | +0.57% | 0.18x |
| 6 | XBT/USD | 63.824 | 47525 | -0.03% | 1.00x |
| 7 | TNSR/USD | 63.349 | 0.01594 | -0.25% | 6.52x |
| 8 | ETH/USD | 58.730 | 1456.59 | +0.02% | 0.50x |
| 9 | XMR/USD | 48.175 | 343.97 | +1.80% | 6.28x |
| 10 | TRX/USD | 47.337 | 0.272461 | -0.03% | 2.63x |
| 11 | SENT/USD | 46.372 | 0.026456 | +0.49% | 1.90x |
| 12 | XPL/USD | 33.101 | 0.02535 | +0.24% | 13.93x |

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

- Persisted scans: 3948; predictions: 37613; observations: 2389052.
- Matured sampled outcomes across 1/6/24/48h: 109638; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 883 (sampled only; not a success-rate estimate).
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

**Writer:** 49041348744 · **Generation:** 3948 · **Legacy run:** 49041348744
**Main quote time:** 2026-12-12T23:45:29.060873+00:00 · **Legacy report time:** 2026-12-12T23:46:05.789380+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 39.61 | 83.29 | -0.28% | 4.03x | STRONG 72/100 | HIGH 61/100 | Watch |
| 2 | QNT/USD | 122.27 | 78.15 | -0.96% | 0.45x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 3 | TNSR/USD | 0.01594 | 77.10 | -0.25% | 6.52x | MODERATE 59/100 | EXTREME 85/100 | Do nothing |
| 4 | XMR/USD ⭐ | 343.97 | 72.19 | +1.80% | 6.28x | STRONG 86/100 | HIGH 67/100 | Consider small entry |
| 5 | DGAI/USD | 0.82853 | 69.66 | +0.49% | 0.86x | MODERATE 50/100 | VERY_HIGH 84/100 | Watch |
| 6 | FLR/USD | 0.004278 | 66.33 | -0.44% | 0.77x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | XBT/USD | 47525 | 63.73 | -0.03% | 1.00x | WEAK 42/100 | HIGH 68/100 | Watch |
| 8 | ICNT/USD | 0.2812 | 62.65 | +0.57% | 0.18x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 9 | TRX/USD | 0.272461 | 62.17 | -0.03% | 2.63x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 10 | SENT/USD ⭐ | 0.026456 | 57.76 | +0.49% | 1.90x | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 11 | ETH/USD | 1456.59 | 53.78 | +0.02% | 0.50x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | XPL/USD | 0.02535 | 49.29 | +0.24% | 13.93x | STRONG 80/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 342.69 | 66.70 | +1.80% | 6.28x | 8323 | STRONG 83/100 | VERY_HIGH 77/100 | Watch |
| 2 | SENT/USD ⭐ | 0.026456 | 66.15 | +0.49% | 1.90x | 4331 | STRONG 88/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** XMR/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
