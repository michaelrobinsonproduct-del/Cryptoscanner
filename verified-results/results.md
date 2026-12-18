# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T17:32:26.694302+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50348982589
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d147f67c015fe7db1e1490f379d848d79f741ddd (atomic ledger/results publication)
**Ledger generation:** 4605 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00874 | 98.528 | 93.754 | +9.66% | +0.92% | 1.02x | 11.5 | 2026-12-18T17:32:18.465617+00:00 | Not calibrated | STRONG 79/100 | HIGH 68/100 | Watch | WATCH |
| 2 | VVV/USD | 27.448 | 94.996 | 88.088 | +5.22% | -1.62% | 4.93x | 6.9 | 2026-12-18T17:32:18.465617+00:00 | Not calibrated | STRONG 77/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | NEAR/USD | 2.3147 | 91.650 | 78.416 | +3.81% | -0.35% | 3.19x | 6.5 | 2026-12-18T17:32:18.465617+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LINK/USD | 7.69454 | 86.862 | 75.343 | +3.29% | -0.70% | 5.23x | 5.4 | 2026-12-18T17:32:18.465617+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1487.81 | 80.321 | 80.510 | +3.65% | -0.26% | 1.11x | 0.1 | 2026-12-18T17:32:18.465617+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SUI/USD | 0.578 | 76.027 | 78.362 | +3.58% | -0.33% | 0.93x | 3.5 | 2026-12-18T17:32:18.465617+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 7 | HYPE/USD | 64.85 | 73.286 | 79.662 | +3.74% | +0.02% | 0.35x | 3.1 | 2026-12-18T17:32:18.465617+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | STRK/USD | 0.04343 | 71.212 | 68.290 | +6.60% | +0.56% | 1.01x | 23.0 | 2026-12-18T17:32:18.465617+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | XBT/USD | 45335.8 | 67.108 | 63.763 | +1.25% | +0.11% | 1.28x | 0.0 | 2026-12-18T17:32:18.465617+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 10 | CC/USD | 0.07604 | 62.467 | 66.497 | +3.89% | +0.13% | 0.53x | 1.3 | 2026-12-18T17:32:18.465617+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TAO/USD | 162.7553 | 60.450 | 67.088 | +2.29% | -0.01% | 0.34x | 7.9 | 2026-12-18T17:32:18.465617+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SOL/USD | 56.87 | 55.612 | 64.615 | +1.50% | +0.11% | 0.05x | 1.8 | 2026-12-18T17:32:18.465617+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 93.754 | 0.00874 | +0.92% | 1.02x |
| 2 | VVV/USD | 88.088 | 27.448 | -1.62% | 4.93x |
| 3 | ETH/USD | 80.510 | 1487.81 | -0.26% | 1.11x |
| 4 | HYPE/USD | 79.662 | 64.85 | +0.02% | 0.35x |
| 5 | NEAR/USD | 78.416 | 2.3147 | -0.35% | 3.19x |
| 6 | SUI/USD | 78.362 | 0.578 | -0.33% | 0.93x |
| 7 | LINK/USD | 75.343 | 7.69454 | -0.70% | 5.23x |
| 8 | STRK/USD | 68.290 | 0.04343 | +0.56% | 1.01x |
| 9 | TAO/USD | 67.088 | 162.7553 | -0.01% | 0.34x |
| 10 | CC/USD | 66.497 | 0.07604 | +0.13% | 0.53x |
| 11 | SOL/USD | 64.615 | 56.87 | +0.11% | 0.05x |
| 12 | XBT/USD | 63.763 | 45335.8 | +0.11% | 1.28x |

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

- Persisted scans: 4605; predictions: 45124; observations: 2782949.
- Matured sampled outcomes across 1/6/24/48h: 134664; gap abstentions: 41885. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50348982589 · **Generation:** 4605 · **Legacy run:** 50348982589
**Main quote time:** 2026-12-18T17:32:26.694302+00:00 · **Legacy report time:** 2026-12-18T17:33:06.324926+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00874 | 98.53 | +0.92% | 1.02x | STRONG 89/100 | HIGH 68/100 | Watch |
| 2 | VVV/USD | 27.448 | 95.00 | -1.62% | 4.93x | STRONG 77/100 | HIGH 65/100 | Do nothing |
| 3 | NEAR/USD | 2.3147 | 91.65 | -0.35% | 3.19x | STRONG 76/100 | HIGH 61/100 | Watch |
| 4 | LINK/USD | 7.69454 | 86.86 | -0.70% | 5.23x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1487.81 | 80.32 | -0.26% | 1.11x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 6 | SUI/USD | 0.578 | 76.03 | -0.33% | 0.93x | WEAK 43/100 | HIGH 68/100 | Watch |
| 7 | HYPE/USD | 64.85 | 73.29 | +0.02% | 0.35x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | STRK/USD ⭐ | 0.04343 | 71.21 | +0.56% | 1.01x | STRONG 71/100 | VERY_HIGH 79/100 | Watch |
| 9 | XBT/USD | 45335.8 | 67.11 | +0.11% | 1.28x | MODERATE 59/100 | HIGH 55/100 | Watch |
| 10 | CC/USD | 0.07604 | 62.47 | +0.13% | 0.53x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 11 | TAO/USD | 162.7553 | 60.45 | -0.01% | 0.34x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 12 | SOL/USD | 56.87 | 55.61 | +0.11% | 0.05x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00874 | 87.52 | +0.92% | 1.02x | 11960 | STRONG 84/100 | HIGH 68/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04343 | 74.59 | +0.56% | 1.01x | 3110 | STRONG 72/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** MON/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
