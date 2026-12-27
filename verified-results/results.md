# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T20:14:06.700031+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52163458484
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b15b6ada4e1c43cb1abd6b6ae9bf41e5552fbd93 (atomic ledger/results publication)
**Ledger generation:** 5603 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 402.12 | 77.997 | 78.280 | +3.34% | -0.16% | 1.05x | 0.2 | 2026-12-27T20:13:59.935820+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003342 | 75.432 | 79.152 | +6.81% | +0.24% | 0.51x | 6.0 | 2026-12-27T20:13:59.935820+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SPX/USD | 0.2781 | 71.995 | 60.217 | +5.98% | -0.64% | 5.69x | 25.3 | 2026-12-27T20:13:59.935820+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | NIGHT/USD | 0.04019 | 69.833 | 74.818 | +4.83% | -0.93% | 0.97x | 5.0 | 2026-12-27T20:13:59.935820+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XBT/USD | 50055.7 | 68.737 | 65.747 | +1.54% | -0.24% | 1.42x | 0.0 | 2026-12-27T20:13:59.935820+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ZEC/USD | 821.3 | 68.430 | 69.591 | +2.20% | -0.75% | 1.26x | 1.6 | 2026-12-27T20:13:59.935820+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.71871 | 68.101 | 69.226 | +4.30% | -0.01% | 0.89x | 8.2 | 2026-12-27T20:13:59.935820+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SOL/USD | 60.87 | 62.041 | 65.277 | +1.59% | -0.36% | 0.86x | 1.6 | 2026-12-27T20:13:59.935820+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ETH/USD | 1603.56 | 59.438 | 66.253 | +1.61% | -0.20% | 0.42x | 0.1 | 2026-12-27T20:13:59.935820+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LTC/USD | 42.38 | 51.611 | 50.452 | +0.47% | -0.47% | 1.35x | 2.4 | 2026-12-27T20:13:59.935820+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SHIB/USD | 3.204e-06 | 51.529 | 37.775 | +1.10% | -0.25% | 5.64x | 3.1 | 2026-12-27T20:13:59.935820+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | LINK/USD | 7.89071 | 48.001 | 44.882 | +0.95% | -0.45% | 1.54x | 1.1 | 2026-12-27T20:13:59.935820+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 79.152 | 0.003342 | +0.24% | 0.51x |
| 2 | XMR/USD | 78.280 | 402.12 | -0.16% | 1.05x |
| 3 | NIGHT/USD | 74.818 | 0.04019 | -0.93% | 0.97x |
| 4 | ZEC/USD | 69.591 | 821.3 | -0.75% | 1.26x |
| 5 | DGAI/USD | 69.226 | 0.71871 | -0.01% | 0.89x |
| 6 | ETH/USD | 66.253 | 1603.56 | -0.20% | 0.42x |
| 7 | XBT/USD | 65.747 | 50055.7 | -0.24% | 1.42x |
| 8 | SOL/USD | 65.277 | 60.87 | -0.36% | 0.86x |
| 9 | SPX/USD | 60.217 | 0.2781 | -0.64% | 5.69x |
| 10 | LTC/USD | 50.452 | 42.38 | -0.47% | 1.35x |
| 11 | LINK/USD | 44.882 | 7.89071 | -0.45% | 1.54x |
| 12 | SHIB/USD | 37.775 | 3.204e-06 | -0.25% | 5.64x |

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

- Persisted scans: 5603; predictions: 54108; observations: 3383507.
- Matured sampled outcomes across 1/6/24/48h: 164159; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52163458484 · **Generation:** 5603 · **Legacy run:** 52163458484
**Main quote time:** 2026-12-27T20:14:06.700031+00:00 · **Legacy report time:** 2026-12-27T20:14:33.439464+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 402.12 | 78.00 | -0.16% | 1.05x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 2 | PUMP/USD | 0.003342 | 75.43 | +0.24% | 0.51x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 3 | SPX/USD | 0.2781 | 72.00 | -0.64% | 5.69x | MODERATE 56/100 | EXTREME 85/100 | Do nothing |
| 4 | NIGHT/USD | 0.04019 | 69.83 | -0.93% | 0.97x | WEAK 40/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD | 50055.7 | 68.74 | -0.24% | 1.42x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | ZEC/USD | 821.3 | 68.43 | -0.75% | 1.26x | WEAK 44/100 | HIGH 61/100 | Watch |
| 7 | DGAI/USD | 0.71871 | 68.10 | -0.01% | 0.89x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | SOL/USD | 60.87 | 62.04 | -0.36% | 0.86x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | ETH/USD | 1603.56 | 59.44 | -0.20% | 0.42x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | LTC/USD | 42.38 | 51.61 | -0.47% | 1.35x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 11 | SHIB/USD | 3.204e-06 | 51.53 | -0.25% | 5.64x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 12 | LINK/USD | 7.89071 | 48.00 | -0.45% | 1.54x | WEAK 44/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
