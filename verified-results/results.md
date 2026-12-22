# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T09:28:28.711139+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51021612759
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5eb79bac75d3da66982874b2c914cca8dafa8718 (atomic ledger/results publication)
**Ledger generation:** 4999 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10105 | 98.033 | 86.366 | +4.83% | -0.67% | 3.44x | 5.0 | 2026-12-22T09:28:22.100860+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 2 | WLD/USD | 0.2566 | 93.524 | 75.866 | +7.32% | +2.96% | 1.29x | 11.7 | 2026-12-22T09:28:22.100860+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.15609 | 87.121 | 89.736 | +5.69% | +0.48% | 0.50x | 10.3 | 2026-12-22T09:28:22.100860+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | CC/USD | 0.08482 | 83.725 | 74.069 | +5.68% | +0.05% | 1.94x | 5.9 | 2026-12-22T09:28:22.100860+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 65.4 | 73.180 | 55.941 | +0.35% | +0.93% | 2.26x | 3.1 | 2026-12-22T09:28:22.100860+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | TAO/USD | 167.2732 | 72.372 | 50.524 | +0.30% | +1.37% | 4.71x | 8.1 | 2026-12-22T09:28:22.100860+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ZEC/USD | 618.93 | 71.611 | 66.053 | +1.59% | +0.55% | 1.28x | 0.2 | 2026-12-22T09:28:22.100860+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XBT/USD | 45561.5 | 69.272 | 63.758 | +1.25% | +0.15% | 1.48x | 0.0 | 2026-12-22T09:28:22.100860+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 9 | VVV/USD | 29.543 | 67.102 | 58.471 | +1.49% | +0.13% | 1.80x | 4.1 | 2026-12-22T09:28:22.100860+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.04531 | 53.854 | 37.081 | +0.49% | +0.35% | 2.81x | 2.2 | 2026-12-22T09:28:22.100860+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.926e-06 | 52.927 | 36.906 | +0.36% | +0.20% | 4.87x | 5.1 | 2026-12-22T09:28:22.100860+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 12 | DGAI/USD | 0.72895 | 50.875 | 53.055 | +3.47% | -0.29% | 0.93x | 29.6 | 2026-12-22T09:28:22.100860+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 89.736 | 0.15609 | +0.48% | 0.50x |
| 2 | ALGO/USD | 86.366 | 0.10105 | -0.67% | 3.44x |
| 3 | WLD/USD | 75.866 | 0.2566 | +2.96% | 1.29x |
| 4 | CC/USD | 74.069 | 0.08482 | +0.05% | 1.94x |
| 5 | ZEC/USD | 66.053 | 618.93 | +0.55% | 1.28x |
| 6 | XBT/USD | 63.758 | 45561.5 | +0.15% | 1.48x |
| 7 | VVV/USD | 58.471 | 29.543 | +0.13% | 1.80x |
| 8 | HYPE/USD | 55.941 | 65.4 | +0.93% | 2.26x |
| 9 | DGAI/USD | 53.055 | 0.72895 | -0.29% | 0.93x |
| 10 | TAO/USD | 50.524 | 167.2732 | +1.37% | 4.71x |
| 11 | HBAR/USD | 37.081 | 0.04531 | +0.35% | 2.81x |
| 12 | PEPE/USD | 36.906 | 3.926e-06 | +0.20% | 4.87x |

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

- Persisted scans: 4999; predictions: 48644; observations: 3020503.
- Matured sampled outcomes across 1/6/24/48h: 142550; gap abstentions: 48749. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 998 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51021612759 · **Generation:** 4999 · **Legacy run:** 51021612759
**Main quote time:** 2026-12-22T09:28:28.711139+00:00 · **Legacy report time:** 2026-12-22T09:29:19.673267+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10105 | 98.03 | -0.67% | 3.44x | STRONG 79/100 | HIGH 61/100 | Watch |
| 2 | WLD/USD ⭐ | 0.2566 | 93.52 | +2.96% | 1.29x | STRONG 87/100 | HIGH 61/100 | Watch |
| 3 | ONDO/USD | 0.15609 | 87.12 | +0.48% | 0.50x | MODERATE 69/100 | VERY_HIGH 76/100 | Watch |
| 4 | CC/USD | 0.08482 | 83.72 | +0.05% | 1.94x | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD ⭐ | 65.4 | 73.18 | +0.93% | 2.26x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | TAO/USD | 167.2732 | 72.37 | +1.37% | 4.71x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | ZEC/USD ⭐ | 618.93 | 71.61 | +0.55% | 1.28x | STRONG 81/100 | HIGH 55/100 | Watch |
| 8 | XBT/USD ⭐ | 45561.5 | 69.27 | +0.15% | 1.48x | STRONG 80/100 | HIGH 55/100 | Watch |
| 9 | VVV/USD ⭐ | 29.543 | 67.10 | +0.13% | 1.80x | STRONG 79/100 | HIGH 55/100 | Watch |
| 10 | HBAR/USD | 0.04531 | 53.85 | +0.35% | 2.81x | STRONG 82/100 | HIGH 60/100 | Watch |
| 11 | PEPE/USD | 3.926e-06 | 52.93 | +0.20% | 4.87x | STRONG 81/100 | HIGH 55/100 | Watch |
| 12 | DGAI/USD | 0.72895 | 50.88 | -0.29% | 0.93x | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2546 | 83.17 | +2.96% | 1.29x | 4577 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | GEN/USD | 0.03321 | 78.27 | +1.39% | 1.02x | 9092 | MODERATE 59/100 | VERY_HIGH 84/100 | Watch |
| 3 | XBT/USD ⭐ | 45557.4 | 69.23 | +0.15% | 1.48x | 160093 | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD ⭐ | 29.553 | 64.18 | +0.13% | 1.80x | 7564 | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD ⭐ | 616.58 | 60.47 | +0.55% | 1.28x | 24791 | STRONG 75/100 | HIGH 55/100 | Watch |
| 6 | HYPE/USD ⭐ | 65.38 | 57.57 | +0.93% | 2.26x | 12516 | STRONG 94/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** WLD/USD, HYPE/USD, ZEC/USD, XBT/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
