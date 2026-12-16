# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T07:54:54.716409+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49747277183
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b160d605778188cada4bb0bf63f34e0351271491 (atomic ledger/results publication)
**Ledger generation:** 4355 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 358.67 | 89.518 | 69.847 | +2.68% | +0.93% | 2.88x | 7.8 | 2026-12-16T07:54:46.273335+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 150.6374 | 85.780 | 82.810 | +4.31% | +0.13% | 1.23x | 4.7 | 2026-12-16T07:54:46.273335+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 3 | LTC/USD | 42.25 | 76.097 | 80.901 | +4.04% | -0.02% | 0.53x | 4.7 | 2026-12-16T07:54:46.273335+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.8126 | 73.461 | 70.737 | +7.20% | +0.48% | 1.03x | 16.0 | 2026-12-16T07:54:46.273335+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | AVAX/USD | 5.61 | 70.781 | 53.447 | +2.19% | +0.47% | 6.39x | 1.8 | 2026-12-16T07:54:46.273335+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | VVV/USD | 23.923 | 69.776 | 72.140 | +3.93% | +0.36% | 0.58x | 8.4 | 2026-12-16T07:54:46.273335+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HYPE/USD | 63.39 | 65.853 | 69.559 | +2.19% | +0.57% | 0.34x | 1.6 | 2026-12-16T07:54:46.273335+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 55.56 | 61.435 | 63.549 | +1.35% | +0.42% | 0.58x | 1.8 | 2026-12-16T07:54:46.273335+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XBT/USD | 44458.1 | 61.340 | 58.460 | +0.50% | +0.49% | 1.04x | 0.0 | 2026-12-16T07:54:46.273335+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PONS/USD | 0.145 | 59.576 | 67.308 | +5.61% | -0.82% | 0.64x | 6.9 | 2026-12-16T07:54:46.273335+00:00 | Not calibrated | WEAK 35/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1393.73 | 58.967 | 62.359 | +1.06% | +0.17% | 0.57x | 0.1 | 2026-12-16T07:54:46.273335+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5313 | 55.868 | 53.894 | +0.38% | +0.38% | 1.01x | 3.8 | 2026-12-16T07:54:46.273335+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 82.810 | 150.6374 | +0.13% | 1.23x |
| 2 | LTC/USD | 80.901 | 42.25 | -0.02% | 0.53x |
| 3 | VVV/USD | 72.140 | 23.923 | +0.36% | 0.58x |
| 4 | TRUMP/USD | 70.737 | 0.8126 | +0.48% | 1.03x |
| 5 | XMR/USD | 69.847 | 358.67 | +0.93% | 2.88x |
| 6 | HYPE/USD | 69.559 | 63.39 | +0.57% | 0.34x |
| 7 | PONS/USD | 67.308 | 0.145 | -0.82% | 0.64x |
| 8 | SOL/USD | 63.549 | 55.56 | +0.42% | 0.58x |
| 9 | ETH/USD | 62.359 | 1393.73 | +0.17% | 0.57x |
| 10 | XBT/USD | 58.460 | 44458.1 | +0.49% | 1.04x |
| 11 | SUI/USD | 53.894 | 0.5313 | +0.38% | 1.01x |
| 12 | AVAX/USD | 53.447 | 5.61 | +0.47% | 6.39x |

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

- Persisted scans: 4355; predictions: 42154; observations: 2633045.
- Matured sampled outcomes across 1/6/24/48h: 124001; gap abstentions: 39459. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49747277183 · **Generation:** 4355 · **Legacy run:** 49747277183
**Main quote time:** 2026-12-16T07:54:54.716409+00:00 · **Legacy report time:** 2026-12-16T07:55:29.485387+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 358.67 | 89.52 | +0.93% | 2.88x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 150.6374 | 85.78 | +0.13% | 1.23x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 3 | LTC/USD ⭐ | 42.25 | 76.10 | -0.02% | 0.53x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 4 | TRUMP/USD | 0.8126 | 73.46 | +0.48% | 1.03x | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 5 | AVAX/USD ⭐ | 5.61 | 70.78 | +0.47% | 6.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | VVV/USD | 23.923 | 69.78 | +0.36% | 0.58x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | HYPE/USD | 63.39 | 65.85 | +0.57% | 0.34x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 55.56 | 61.44 | +0.42% | 0.58x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | XBT/USD | 44458.1 | 61.34 | +0.49% | 1.04x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 10 | PONS/USD | 0.145 | 59.58 | -0.82% | 0.64x | WEAK 35/100 | EXTREME 88/100 | Do nothing |
| 11 | ETH/USD | 1393.73 | 58.97 | +0.17% | 0.57x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.5313 | 55.87 | +0.38% | 1.01x | MODERATE 63/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.25 | 99.57 | +0.81% | 1.47x | 20700 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 358.72 | 80.27 | +0.98% | 3.09x | 9966 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | BASED/USD | 0.05154 | 79.81 | +1.82% | 1.29x | 4330 | STRONG 70/100 | HIGH 66/100 | Watch |
| 4 | AVAX/USD ⭐ | 5.61 | 75.08 | +0.66% | 6.30x | 3885 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, LTC/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
