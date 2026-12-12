# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T09:20:20.690510+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48956579258
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bc665455afc6878592ff0155e90b976eec59df29 (atomic ledger/results publication)
**Ledger generation:** 3886 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47541.8 | 78.642 | 64.074 | +1.30% | -0.09% | 3.73x | 0.0 | 2026-12-12T09:20:14.156935+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1461.83 | 75.483 | 61.261 | +0.90% | -0.16% | 2.63x | 0.1 | 2026-12-12T09:20:14.156935+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1324 | 69.914 | 68.835 | +10.79% | +0.46% | 0.88x | 15.1 | 2026-12-12T09:20:14.156935+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | ZEC/USD | 742.08 | 69.736 | 77.861 | +3.51% | -0.61% | 0.49x | 3.4 | 2026-12-12T09:20:14.156935+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SOL/USD | 57.69 | 62.522 | 59.021 | +0.70% | -0.19% | 1.45x | 1.7 | 2026-12-12T09:20:14.156935+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.77929 | 59.703 | 59.382 | +0.67% | +0.07% | 1.00x | 0.6 | 2026-12-12T09:20:14.156935+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 7 | VVV/USD | 22.372 | 54.932 | 57.337 | +2.31% | +0.42% | 0.55x | 8.0 | 2026-12-12T09:20:14.156935+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0476752 | 50.680 | 49.084 | +0.84% | -0.25% | 1.29x | 0.1 | 2026-12-12T09:20:14.156935+00:00 | Not calibrated | WEAK 35/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SUI/USD | 0.583 | 48.952 | 53.715 | +1.00% | -0.09% | 0.57x | 3.4 | 2026-12-12T09:20:14.156935+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.626e-06 | 44.413 | 41.407 | +0.75% | -0.33% | 1.47x | 2.8 | 2026-12-12T09:20:14.156935+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 11 | FLR/USD | 0.004154 | 43.222 | 54.300 | +3.51% | -0.50% | 0.14x | 2.4 | 2026-12-12T09:20:14.156935+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | BNB/USD | 449.62 | 40.289 | 41.040 | +0.92% | -0.04% | 0.94x | 2.2 | 2026-12-12T09:20:14.156935+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 77.861 | 742.08 | -0.61% | 0.49x |
| 2 | PONS/USD | 68.835 | 0.1324 | +0.46% | 0.88x |
| 3 | XBT/USD | 64.074 | 47541.8 | -0.09% | 3.73x |
| 4 | ETH/USD | 61.261 | 1461.83 | -0.16% | 2.63x |
| 5 | XRP/USD | 59.382 | 0.77929 | +0.07% | 1.00x |
| 6 | SOL/USD | 59.021 | 57.69 | -0.19% | 1.45x |
| 7 | VVV/USD | 57.337 | 22.372 | +0.42% | 0.55x |
| 8 | FLR/USD | 54.300 | 0.004154 | -0.50% | 0.14x |
| 9 | SUI/USD | 53.715 | 0.583 | -0.09% | 0.57x |
| 10 | XDG/USD | 49.084 | 0.0476752 | -0.25% | 1.29x |
| 11 | PEPE/USD | 41.407 | 3.626e-06 | -0.33% | 1.47x |
| 12 | BNB/USD | 41.040 | 449.62 | -0.04% | 0.94x |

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

- Persisted scans: 3886; predictions: 36869; observations: 2351771.
- Matured sampled outcomes across 1/6/24/48h: 106629; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 800 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48956579258 · **Generation:** 3886 · **Legacy run:** 48956579258
**Main quote time:** 2026-12-12T09:20:20.690510+00:00 · **Legacy report time:** 2026-12-12T09:21:02.388316+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 47541.8 | 78.64 | -0.09% | 3.73x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1461.83 | 75.48 | -0.16% | 2.63x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | PONS/USD | 0.1324 | 69.91 | +0.46% | 0.88x | MODERATE 60/100 | VERY_HIGH 80/100 | Watch |
| 4 | ZEC/USD | 742.08 | 69.74 | -0.61% | 0.49x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | SOL/USD | 57.69 | 62.52 | -0.19% | 1.45x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.77929 | 59.70 | +0.07% | 1.00x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 7 | VVV/USD | 22.372 | 54.93 | +0.42% | 0.55x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | XDG/USD | 0.0476752 | 50.68 | -0.25% | 1.29x | WEAK 35/100 | HIGH 61/100 | Watch |
| 9 | SUI/USD | 0.583 | 48.95 | -0.09% | 0.57x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PEPE/USD | 3.626e-06 | 44.41 | -0.33% | 1.47x | WEAK 42/100 | HIGH 61/100 | Watch |
| 11 | FLR/USD | 0.004154 | 43.22 | -0.50% | 0.14x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 12 | BNB/USD | 449.62 | 40.29 | -0.04% | 0.94x | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing |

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
