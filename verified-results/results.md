# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T18:30:33.916185+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49146605538
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8f8a8b2aa4aadff48d7736289b16e1b2b01d3b8d (atomic ledger/results publication)
**Ledger generation:** 4030 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.7 | 84.594 | 81.516 | +4.06% | +0.13% | 1.24x | 3.2 | 2026-12-13T18:30:27.694931+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ETH/USD | 1477.12 | 79.080 | 64.384 | +1.35% | -0.06% | 4.30x | 0.1 | 2026-12-13T18:30:27.694931+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 48053.9 | 77.503 | 61.624 | +0.95% | +0.18% | 3.21x | 0.0 | 2026-12-13T18:30:27.694931+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 725.96 | 77.441 | 63.912 | +1.68% | -0.29% | 7.97x | 5.6 | 2026-12-13T18:30:27.694931+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 57.81 | 77.185 | 62.963 | +1.26% | -0.16% | 6.02x | 1.7 | 2026-12-13T18:30:27.694931+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5554 | 69.689 | 53.334 | +3.21% | +0.27% | 2.50x | 1.8 | 2026-12-13T18:30:27.694931+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Watch | WATCH |
| 7 | UNI/USD | 3.9637 | 69.358 | 69.991 | +4.68% | -0.09% | 0.98x | 7.1 | 2026-12-13T18:30:27.694931+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 8 | KAS/USD | 0.02438 | 67.464 | 72.906 | +9.43% | +0.54% | 0.19x | 16.4 | 2026-12-13T18:30:27.694931+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | XRP/USD | 0.78963 | 63.903 | 65.581 | +1.60% | +0.14% | 0.76x | 1.3 | 2026-12-13T18:30:27.694931+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.5113 | 59.897 | 63.395 | +1.54% | -0.18% | 0.74x | 4.8 | 2026-12-13T18:30:27.694931+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5836 | 58.725 | 42.695 | +0.90% | +0.21% | 10.58x | 1.7 | 2026-12-13T18:30:27.694931+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 12 | VVV/USD | 23.29 | 58.047 | 68.730 | +4.59% | -0.53% | 0.20x | 7.3 | 2026-12-13T18:30:27.694931+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 81.516 | 61.7 | +0.13% | 1.24x |
| 2 | KAS/USD | 72.906 | 0.02438 | +0.54% | 0.19x |
| 3 | UNI/USD | 69.991 | 3.9637 | -0.09% | 0.98x |
| 4 | VVV/USD | 68.730 | 23.29 | -0.53% | 0.20x |
| 5 | XRP/USD | 65.581 | 0.78963 | +0.14% | 0.76x |
| 6 | ETH/USD | 64.384 | 1477.12 | -0.06% | 4.30x |
| 7 | ZEC/USD | 63.912 | 725.96 | -0.29% | 7.97x |
| 8 | NEAR/USD | 63.395 | 2.5113 | -0.18% | 0.74x |
| 9 | SOL/USD | 62.963 | 57.81 | -0.16% | 6.02x |
| 10 | XBT/USD | 61.624 | 48053.9 | +0.18% | 3.21x |
| 11 | DOT/USD | 53.334 | 0.5554 | +0.27% | 2.50x |
| 12 | SUI/USD | 42.695 | 0.5836 | +0.21% | 10.58x |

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

- Persisted scans: 4030; predictions: 38588; observations: 2438416.
- Matured sampled outcomes across 1/6/24/48h: 113515; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 965 (sampled only; not a success-rate estimate).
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

**Writer:** 49146605538 · **Generation:** 4030 · **Legacy run:** 49146605538
**Main quote time:** 2026-12-13T18:30:33.916185+00:00 · **Legacy report time:** 2026-12-13T18:31:14.156352+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.7 | 84.59 | +0.13% | 1.24x | STRONG 77/100 | HIGH 62/100 | Watch |
| 2 | ETH/USD | 1477.12 | 79.08 | -0.06% | 4.30x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 48053.9 | 77.50 | +0.18% | 3.21x | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 725.96 | 77.44 | -0.29% | 7.97x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 57.81 | 77.19 | -0.16% | 6.02x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | DOT/USD ⭐ | 0.5554 | 69.69 | +0.27% | 2.50x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 7 | UNI/USD | 3.9637 | 69.36 | -0.09% | 0.98x | WEAK 40/100 | HIGH 68/100 | Watch |
| 8 | KAS/USD | 0.02438 | 67.46 | +0.54% | 0.19x | MODERATE 59/100 | VERY_HIGH 81/100 | Watch |
| 9 | XRP/USD | 0.78963 | 63.90 | +0.14% | 0.76x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 10 | NEAR/USD | 2.5113 | 59.90 | -0.18% | 0.74x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | SUI/USD | 0.5836 | 58.73 | +0.21% | 10.58x | STRONG 84/100 | HIGH 55/100 | Watch |
| 12 | VVV/USD | 23.29 | 58.05 | -0.53% | 0.20x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.74 | 94.69 | +0.13% | 1.24x | 7583 | STRONG 82/100 | HIGH 62/100 | Watch |
| 2 | DOT/USD ⭐ | 0.5561 | 77.80 | +0.27% | 2.50x | 8768 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | DGAI/USD | 0.85083 | 68.21 | +0.48% | 1.02x | 35918 | MODERATE 59/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** HYPE/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
