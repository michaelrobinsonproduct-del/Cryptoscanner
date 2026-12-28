# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T22:42:50.777993+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52400965538
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0d63ec2b949c05d85c779f5362d5dd2d6e8247ab (atomic ledger/results publication)
**Ledger generation:** 5720 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 807 | 77.941 | 62.087 | +1.50% | +0.17% | 3.82x | 6.8 | 2026-12-28T22:42:43.933250+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003492 | 76.146 | 77.878 | +4.36% | -0.41% | 1.03x | 2.9 | 2026-12-28T22:42:43.933250+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10651 | 70.065 | 67.110 | +4.21% | +0.61% | 0.99x | 7.5 | 2026-12-28T22:42:43.933250+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7675 | 62.800 | 61.985 | +4.86% | +1.17% | 0.50x | 9.1 | 2026-12-28T22:42:43.933250+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | MON/USD | 0.00915 | 60.759 | 57.550 | +4.21% | -0.44% | 1.54x | 21.9 | 2026-12-28T22:42:43.933250+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04005 | 59.560 | 57.229 | +2.22% | -0.12% | 1.30x | 2.5 | 2026-12-28T22:42:43.933250+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 4.6886 | 46.497 | 47.538 | +3.72% | -0.46% | 1.13x | 20.1 | 2026-12-28T22:42:43.933250+00:00 | Not calibrated | WEAK 23/100 | EXTREME 92/100 | Do nothing | WATCH |
| 8 | JTO/USD | 0.167 | 45.675 | 47.364 | +3.25% | +1.01% | 0.32x | 12.6 | 2026-12-28T22:42:43.933250+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | SKY/USD | 0.04471 | 44.361 | 41.583 | +1.50% | +0.13% | 1.21x | 4.5 | 2026-12-28T22:42:43.933250+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 10 | LAPTOP/USD | 0.01042 | 43.948 | 39.734 | +2.66% | +1.42% | 0.71x | 19.2 | 2026-12-28T22:42:43.933250+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | FARTCOIN/USD | 0.06702 | 40.894 | 45.284 | +2.15% | +0.24% | 0.44x | 10.4 | 2026-12-28T22:42:43.933250+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | DGAI/USD | 0.71802 | 29.311 | 31.024 | +0.72% | -0.22% | 0.94x | 35.2 | 2026-12-28T22:42:43.933250+00:00 | Not calibrated | WEAK 5/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 77.878 | 0.003492 | -0.41% | 1.03x |
| 2 | ALGO/USD | 67.110 | 0.10651 | +0.61% | 0.99x |
| 3 | ZEC/USD | 62.087 | 807 | +0.17% | 3.82x |
| 4 | TRUMP/USD | 61.985 | 0.7675 | +1.17% | 0.50x |
| 5 | MON/USD | 57.550 | 0.00915 | -0.44% | 1.54x |
| 6 | NIGHT/USD | 57.229 | 0.04005 | -0.12% | 1.30x |
| 7 | PIEVERSE/USD | 47.538 | 4.6886 | -0.46% | 1.13x |
| 8 | JTO/USD | 47.364 | 0.167 | +1.01% | 0.32x |
| 9 | FARTCOIN/USD | 45.284 | 0.06702 | +0.24% | 0.44x |
| 10 | SKY/USD | 41.583 | 0.04471 | +0.13% | 1.21x |
| 11 | LAPTOP/USD | 39.734 | 0.01042 | +1.42% | 0.71x |
| 12 | DGAI/USD | 31.024 | 0.71802 | -0.22% | 0.94x |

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

- Persisted scans: 5720; predictions: 54814; observations: 3454228.
- Matured sampled outcomes across 1/6/24/48h: 167325; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52400965538 · **Generation:** 5720 · **Legacy run:** 52400965538
**Main quote time:** 2026-12-28T22:42:50.777993+00:00 · **Legacy report time:** 2026-12-28T22:43:24.920424+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 807 | 77.94 | +0.17% | 3.82x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD | 0.003492 | 76.15 | -0.41% | 1.03x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 3 | ALGO/USD | 0.10651 | 70.06 | +0.61% | 0.99x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 4 | TRUMP/USD | 0.7675 | 62.80 | +1.17% | 0.50x | MODERATE 61/100 | VERY_HIGH 75/100 | Watch |
| 5 | MON/USD | 0.00915 | 60.76 | -0.44% | 1.54x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |
| 6 | NIGHT/USD | 0.04005 | 59.56 | -0.12% | 1.30x | WEAK 40/100 | HIGH 61/100 | Watch |
| 7 | PIEVERSE/USD | 4.6886 | 46.50 | -0.46% | 1.13x | WEAK 23/100 | EXTREME 92/100 | Do nothing |
| 8 | JTO/USD | 0.167 | 45.68 | +1.01% | 0.32x | MODERATE 48/100 | EXTREME 88/100 | Do nothing |
| 9 | SKY/USD ⭐ | 0.04471 | 44.36 | +0.13% | 1.21x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 10 | LAPTOP/USD | 0.01042 | 43.95 | +1.42% | 0.71x | MODERATE 47/100 | EXTREME 88/100 | Do nothing |
| 11 | FARTCOIN/USD | 0.06702 | 40.89 | +0.24% | 0.44x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |
| 12 | DGAI/USD | 0.71802 | 29.31 | -0.22% | 0.94x | WEAK 5/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 807.37 | 68.65 | +0.17% | 3.82x | 25662 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | SKY/USD ⭐ | 0.04471 | 53.75 | +0.13% | 1.21x | 3773 | MODERATE 62/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ZEC/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
