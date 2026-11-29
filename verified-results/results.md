# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T20:19:00.788183+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46305380999
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** c37a73ffe54c1dd059febbecd051260764f83986 (atomic ledger/results publication)
**Ledger generation:** 2348 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 750.44 | 82.114 | 85.309 | +4.34% | -0.81% | 1.08x | 0.1 | 2026-11-29T20:18:54.724234+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05501 | 81.727 | 85.329 | +4.46% | -0.49% | 0.88x | 1.8 | 2026-11-29T20:18:54.724234+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.512e-06 | 81.481 | 70.184 | +4.03% | -0.54% | 2.40x | 5.7 | 2026-11-29T20:18:54.724234+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002683 | 77.555 | 71.429 | +5.67% | -0.44% | 1.83x | 7.5 | 2026-11-29T20:18:54.724234+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 5 | DRV/USD | 0.37381 | 74.543 | 76.127 | +8.08% | -0.03% | 0.85x | 3.2 | 2026-11-29T20:18:54.724234+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | HYPE/USD | 65.34 | 73.701 | 83.476 | +4.18% | -0.56% | 0.30x | 1.5 | 2026-11-29T20:18:54.724234+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | LTC/USD | 44.03 | 68.543 | 52.062 | +0.59% | +0.30% | 3.28x | 2.3 | 2026-11-29T20:18:54.724234+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 72.08 | 67.513 | 70.197 | +2.27% | -0.28% | 0.87x | 1.4 | 2026-11-29T20:18:54.724234+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 9 | PONS/USD | 0.1156 | 66.246 | 67.427 | +8.65% | +1.30% | 0.23x | 17.3 | 2026-11-29T20:18:54.724234+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | ZRO/USD | 1.136 | 62.761 | 68.002 | +7.17% | -0.09% | 0.52x | 26.5 | 2026-11-29T20:18:54.724234+00:00 | Not calibrated | WEAK 26/100 | EXTREME 93/100 | Do nothing | WATCH |
| 11 | TAO/USD | 186.4654 | 62.228 | 69.373 | +2.56% | -0.24% | 0.41x | 5.2 | 2026-11-29T20:18:54.724234+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | TRUST/USD | 0.05078 | 61.626 | 69.987 | +8.48% | -0.12% | 0.22x | 11.8 | 2026-11-29T20:18:54.724234+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 85.329 | 0.05501 | -0.49% | 0.88x |
| 2 | ZEC/USD | 85.309 | 750.44 | -0.81% | 1.08x |
| 3 | HYPE/USD | 83.476 | 65.34 | -0.56% | 0.30x |
| 4 | DRV/USD | 76.127 | 0.37381 | -0.03% | 0.85x |
| 5 | PUMP/USD | 71.429 | 0.002683 | -0.44% | 1.83x |
| 6 | SOL/USD | 70.197 | 72.08 | -0.28% | 0.87x |
| 7 | PEPE/USD | 70.184 | 3.512e-06 | -0.54% | 2.40x |
| 8 | TRUST/USD | 69.987 | 0.05078 | -0.12% | 0.22x |
| 9 | TAO/USD | 69.373 | 186.4654 | -0.24% | 0.41x |
| 10 | ZRO/USD | 68.002 | 1.136 | -0.09% | 0.52x |
| 11 | PONS/USD | 67.427 | 0.1156 | +1.30% | 0.23x |
| 12 | LTC/USD | 52.062 | 44.03 | +0.30% | 3.28x |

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

- Persisted scans: 2348; predictions: 20589; observations: 1422346.
- Matured sampled outcomes across 1/6/24/48h: 52278; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 170 (sampled only; not a success-rate estimate).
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

**Writer:** 46305380999 · **Generation:** 2348 · **Legacy run:** 46305380999
**Main quote time:** 2026-11-29T20:19:00.788183+00:00 · **Legacy report time:** 2026-11-29T20:19:44.504341+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 750.44 | 82.11 | -0.81% | 1.08x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 2 | NIGHT/USD | 0.05501 | 81.73 | -0.49% | 0.88x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 3 | PEPE/USD | 3.512e-06 | 81.48 | -0.54% | 2.40x | STRONG 71/100 | HIGH 61/100 | Watch |
| 4 | PUMP/USD | 0.002683 | 77.56 | -0.44% | 1.83x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 5 | DRV/USD | 0.37381 | 74.54 | -0.03% | 0.85x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 6 | HYPE/USD | 65.34 | 73.70 | -0.56% | 0.30x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 7 | LTC/USD | 44.03 | 68.54 | +0.30% | 3.28x | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD | 72.08 | 67.51 | -0.28% | 0.87x | WEAK 39/100 | HIGH 68/100 | Watch |
| 9 | PONS/USD | 0.1156 | 66.25 | +1.30% | 0.23x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 10 | ZRO/USD | 1.136 | 62.76 | -0.09% | 0.52x | WEAK 26/100 | EXTREME 93/100 | Do nothing |
| 11 | TAO/USD | 186.4654 | 62.23 | -0.24% | 0.41x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | TRUST/USD | 0.05078 | 61.63 | -0.12% | 0.22x | WEAK 31/100 | EXTREME 94/100 | Do nothing |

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
