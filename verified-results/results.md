# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T19:29:22.171429+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46300732689
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 9407cb12e178d6c307a7d88263234005029be5b6 (atomic ledger/results publication)
**Ledger generation:** 2343 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0549 | 87.114 | 81.134 | +4.25% | +0.18% | 1.51x | 7.3 | 2026-11-29T19:29:13.907198+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PONS/USD | 0.1174 | 83.776 | 71.760 | +10.34% | -0.60% | 5.96x | 8.5 | 2026-11-29T19:29:13.907198+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | DRV/USD | 0.37255 | 82.234 | 69.010 | +7.71% | -0.14% | 2.39x | 17.5 | 2026-11-29T19:29:13.907198+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | HYPE/USD | 65.69 | 81.730 | 87.386 | +4.74% | -0.82% | 0.84x | 1.5 | 2026-11-29T19:29:13.907198+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ZEC/USD | 754.11 | 74.974 | 84.042 | +4.85% | -1.13% | 0.66x | 9.8 | 2026-11-29T19:29:13.907198+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002697 | 71.000 | 73.320 | +6.22% | -0.85% | 1.19x | 11.1 | 2026-11-29T19:29:13.907198+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | ZRO/USD | 1.141 | 64.201 | 72.564 | +7.64% | -0.18% | 0.25x | 17.5 | 2026-11-29T19:29:13.907198+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | SOL/USD | 72.17 | 60.506 | 71.092 | +2.40% | -0.52% | 0.20x | 1.4 | 2026-11-29T19:29:13.907198+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0580167 | 57.660 | 66.094 | +2.31% | -0.38% | 0.35x | 0.6 | 2026-11-29T19:29:13.907198+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | LIGHTER/USD | 2.857 | 57.626 | 70.026 | +11.91% | -0.76% | 0.14x | 17.5 | 2026-11-29T19:29:13.907198+00:00 | Not calibrated | WEAK 29/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | PEPE/USD | 3.509e-06 | 57.519 | 69.817 | +3.94% | -0.57% | 0.05x | 5.7 | 2026-11-29T19:29:13.907198+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TAO/USD | 186.5409 | 57.401 | 67.154 | +2.60% | -0.54% | 0.29x | 9.9 | 2026-11-29T19:29:13.907198+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 87.386 | 65.69 | -0.82% | 0.84x |
| 2 | ZEC/USD | 84.042 | 754.11 | -1.13% | 0.66x |
| 3 | NIGHT/USD | 81.134 | 0.0549 | +0.18% | 1.51x |
| 4 | PUMP/USD | 73.320 | 0.002697 | -0.85% | 1.19x |
| 5 | ZRO/USD | 72.564 | 1.141 | -0.18% | 0.25x |
| 6 | PONS/USD | 71.760 | 0.1174 | -0.60% | 5.96x |
| 7 | SOL/USD | 71.092 | 72.17 | -0.52% | 0.20x |
| 8 | LIGHTER/USD | 70.026 | 2.857 | -0.76% | 0.14x |
| 9 | PEPE/USD | 69.817 | 3.509e-06 | -0.57% | 0.05x |
| 10 | DRV/USD | 69.010 | 0.37255 | -0.14% | 2.39x |
| 11 | TAO/USD | 67.154 | 186.5409 | -0.54% | 0.29x |
| 12 | XDG/USD | 66.094 | 0.0580167 | -0.38% | 0.35x |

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

- Persisted scans: 2343; predictions: 20529; observations: 1419301.
- Matured sampled outcomes across 1/6/24/48h: 52074; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 169 (sampled only; not a success-rate estimate).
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

**Writer:** 46300732689 · **Generation:** 2343 · **Legacy run:** 46300732689
**Main quote time:** 2026-11-29T19:29:22.171429+00:00 · **Legacy report time:** 2026-11-29T19:30:13.080190+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0549 | 87.11 | +0.18% | 1.51x | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | PONS/USD ⭐ | 0.1174 | 83.78 | -0.60% | 5.96x | STRONG 82/100 | VERY_HIGH 73/100 | Watch |
| 3 | DRV/USD | 0.37255 | 82.23 | -0.14% | 2.39x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 4 | HYPE/USD | 65.69 | 81.73 | -0.82% | 0.84x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 5 | ZEC/USD | 754.11 | 74.97 | -1.13% | 0.66x | WEAK 42/100 | VERY_HIGH 80/100 | Watch |
| 6 | PUMP/USD | 0.002697 | 71.00 | -0.85% | 1.19x | WEAK 41/100 | VERY_HIGH 79/100 | Watch |
| 7 | ZRO/USD | 1.141 | 64.20 | -0.18% | 0.25x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 8 | SOL/USD | 72.17 | 60.51 | -0.52% | 0.20x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | XDG/USD | 0.0580167 | 57.66 | -0.38% | 0.35x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | LIGHTER/USD | 2.857 | 57.63 | -0.76% | 0.14x | WEAK 29/100 | EXTREME 87/100 | Do nothing |
| 11 | PEPE/USD | 3.509e-06 | 57.52 | -0.57% | 0.05x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TAO/USD | 186.5409 | 57.40 | -0.54% | 0.29x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05494 | 97.62 | +0.13% | 2.13x | 21225 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PONS/USD ⭐ | 0.1181 | 77.61 | +0.85% | 2.42x | 2488 | STRONG 100/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
