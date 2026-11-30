# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T19:30:57.600676+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46494890591
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 2c010cc6e5de35ea2caf7b09dbe2d5811d5429bf (atomic ledger/results publication)
**Ledger generation:** 2484 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RE/USD | 0.22084 | 74.323 | 67.918 | +11.28% | -0.53% | 1.91x | 22.7 | 2026-11-30T19:30:50.628848+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 2 | SENT/USD | 0.02473 | 70.443 | 52.146 | +3.66% | +0.66% | 2.95x | 8.5 | 2026-11-30T19:30:50.628848+00:00 | Not calibrated | STRONG 90/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | BASED/USD | 0.04306 | 66.071 | 65.382 | +9.32% | +0.09% | 1.02x | 20.9 | 2026-11-30T19:30:50.628848+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | ZEC/USD | 770.29 | 62.763 | 71.587 | +2.65% | -0.62% | 0.43x | 3.9 | 2026-11-30T19:30:50.628848+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0578566 | 61.007 | 57.793 | +0.73% | +0.03% | 1.30x | 0.8 | 2026-11-30T19:30:50.628848+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 6 | 2Z/USD | 0.01705 | 56.731 | 62.020 | +8.74% | +0.24% | 0.35x | 29.4 | 2026-11-30T19:30:50.628848+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | TRUMP/USD | 0.7383 | 51.746 | 59.352 | +4.13% | -1.16% | 0.82x | 10.8 | 2026-11-30T19:30:50.628848+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 8 | SHIB/USD | 3.626e-06 | 45.419 | 35.415 | +1.03% | +0.00% | 2.00x | 8.3 | 2026-11-30T19:30:50.628848+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 9 | DOT/USD | 0.6375 | 41.763 | 38.987 | +1.08% | -0.22% | 1.39x | 3.1 | 2026-11-30T19:30:50.628848+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 10 | AAVE/USD | 92.63 | 34.395 | 39.597 | +1.11% | -0.02% | 0.49x | 7.6 | 2026-11-30T19:30:50.628848+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | CAP/USD | 0.091655 | 31.212 | 29.183 | +0.43% | +0.01% | 1.20x | 12.4 | 2026-11-30T19:30:50.628848+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | LIGHTER/USD | 2.87 | 13.454 | 24.794 | +0.31% | -1.21% | 0.47x | 20.9 | 2026-11-30T19:30:50.628848+00:00 | Not calibrated | WEAK 2/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 71.587 | 770.29 | -0.62% | 0.43x |
| 2 | RE/USD | 67.918 | 0.22084 | -0.53% | 1.91x |
| 3 | BASED/USD | 65.382 | 0.04306 | +0.09% | 1.02x |
| 4 | 2Z/USD | 62.020 | 0.01705 | +0.24% | 0.35x |
| 5 | TRUMP/USD | 59.352 | 0.7383 | -1.16% | 0.82x |
| 6 | XDG/USD | 57.793 | 0.0578566 | +0.03% | 1.30x |
| 7 | SENT/USD | 52.146 | 0.02473 | +0.66% | 2.95x |
| 8 | AAVE/USD | 39.597 | 92.63 | -0.02% | 0.49x |
| 9 | DOT/USD | 38.987 | 0.6375 | -0.22% | 1.39x |
| 10 | SHIB/USD | 35.415 | 3.626e-06 | +0.00% | 2.00x |
| 11 | CAP/USD | 29.183 | 0.091655 | +0.01% | 1.20x |
| 12 | LIGHTER/USD | 24.794 | 2.87 | -1.21% | 0.47x |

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

- Persisted scans: 2484; predictions: 22146; observations: 1505188.
- Matured sampled outcomes across 1/6/24/48h: 57581; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46494890591 · **Generation:** 2484 · **Legacy run:** 46494890591
**Main quote time:** 2026-11-30T19:30:57.600676+00:00 · **Legacy report time:** 2026-11-30T19:32:03.866521+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RE/USD | 0.22084 | 74.32 | -0.53% | 1.91x | MODERATE 47/100 | VERY_HIGH 78/100 | Watch |
| 2 | SENT/USD ⭐ | 0.02473 | 70.44 | +0.66% | 2.95x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | BASED/USD ⭐ | 0.04306 | 66.07 | +0.09% | 1.02x | MODERATE 58/100 | EXTREME 86/100 | Do nothing |
| 4 | ZEC/USD | 770.29 | 62.76 | -0.62% | 0.43x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 5 | XDG/USD | 0.0578566 | 61.01 | +0.03% | 1.30x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 6 | 2Z/USD | 0.01705 | 56.73 | +0.24% | 0.35x | MODERATE 48/100 | EXTREME 87/100 | Do nothing |
| 7 | TRUMP/USD | 0.7383 | 51.75 | -1.16% | 0.82x | WEAK 26/100 | VERY_HIGH 83/100 | Do nothing |
| 8 | SHIB/USD | 3.626e-06 | 45.42 | +0.00% | 2.00x | MODERATE 68/100 | HIGH 60/100 | Watch |
| 9 | DOT/USD | 0.6375 | 41.76 | -0.22% | 1.39x | WEAK 41/100 | HIGH 66/100 | Watch |
| 10 | AAVE/USD | 92.63 | 34.40 | -0.02% | 0.49x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | CAP/USD | 0.091655 | 31.21 | +0.01% | 1.20x | WEAK 36/100 | VERY_HIGH 73/100 | Watch |
| 12 | LIGHTER/USD | 2.87 | 13.45 | -1.21% | 0.47x | WEAK 2/100 | EXTREME 97/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.024719 | 79.31 | +0.66% | 2.95x | 3651 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | BASED/USD ⭐ | 0.04294 | 55.35 | +0.09% | 1.02x | 776 | MODERATE 58/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** SENT/USD, BASED/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
