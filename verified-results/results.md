# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T16:44:42.080197+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46464424068
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 75dae9711837f42013cdfa0253a88a65a0d0adb0 (atomic ledger/results publication)
**Ledger generation:** 2468 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 769.9 | 75.821 | 71.417 | +2.60% | -2.12% | 4.43x | 3.5 | 2026-11-30T16:44:35.640784+00:00 | Not calibrated | MODERATE 68/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | BLESS/USD | 0.015222 | 74.415 | 57.192 | +10.53% | +0.44% | 17.16x | 43.3 | 2026-11-30T16:44:35.640784+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | 2Z/USD | 0.01705 | 65.042 | 73.398 | +8.74% | -1.51% | 0.92x | 5.9 | 2026-11-30T16:44:35.640784+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 4 | SKY/USD | 0.04915 | 56.821 | 65.295 | +4.91% | -0.72% | 0.51x | 10.2 | 2026-11-30T16:44:35.640784+00:00 | Not calibrated | WEAK 28/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | DOT/USD | 0.64 | 55.543 | 42.173 | +1.47% | -0.33% | 6.36x | 1.6 | 2026-11-30T16:44:35.640784+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 6 | LUNA/USD | 4.773e-05 | 48.665 | 55.898 | +3.69% | -0.35% | 0.45x | 2.1 | 2026-11-30T16:44:35.640784+00:00 | Not calibrated | WEAK 29/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | FUN/USD | 0.01169 | 45.748 | 48.868 | +3.54% | +0.09% | 0.65x | 17.1 | 2026-11-30T16:44:35.640784+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | SENT/USD | 0.024473 | 41.041 | 44.764 | +2.59% | -0.12% | 0.69x | 8.2 | 2026-11-30T16:44:35.640784+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | AAVE/USD | 92.38 | 34.071 | 36.832 | +0.84% | -0.08% | 0.76x | 8.7 | 2026-11-30T16:44:35.640784+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | ATOM/USD | 1.1802 | 30.174 | 37.907 | +1.60% | -0.68% | 0.57x | 10.2 | 2026-11-30T16:44:35.640784+00:00 | Not calibrated | WEAK 15/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07455 | 28.564 | 35.789 | +0.27% | -0.31% | 0.43x | 2.7 | 2026-11-30T16:44:35.640784+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | DRV/USD | 0.3735 | 28.445 | 36.915 | +0.64% | -0.21% | 0.26x | 5.4 | 2026-11-30T16:44:35.640784+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | 2Z/USD | 73.398 | 0.01705 | -1.51% | 0.92x |
| 2 | ZEC/USD | 71.417 | 769.9 | -2.12% | 4.43x |
| 3 | SKY/USD | 65.295 | 0.04915 | -0.72% | 0.51x |
| 4 | BLESS/USD | 57.192 | 0.015222 | +0.44% | 17.16x |
| 5 | LUNA/USD | 55.898 | 4.773e-05 | -0.35% | 0.45x |
| 6 | FUN/USD | 48.868 | 0.01169 | +0.09% | 0.65x |
| 7 | SENT/USD | 44.764 | 0.024473 | -0.12% | 0.69x |
| 8 | DOT/USD | 42.173 | 0.64 | -0.33% | 6.36x |
| 9 | ATOM/USD | 37.907 | 1.1802 | -0.68% | 0.57x |
| 10 | DRV/USD | 36.915 | 0.3735 | -0.21% | 0.26x |
| 11 | AAVE/USD | 36.832 | 92.38 | -0.08% | 0.76x |
| 12 | CC/USD | 35.789 | 0.07455 | -0.31% | 0.43x |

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

- Persisted scans: 2468; predictions: 21958; observations: 1495428.
- Matured sampled outcomes across 1/6/24/48h: 56941; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 46464424068 · **Generation:** 2468 · **Legacy run:** 46464424068
**Main quote time:** 2026-11-30T16:44:42.080197+00:00 · **Legacy report time:** 2026-11-30T16:45:46.821603+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 769.9 | 75.82 | -2.12% | 4.43x | MODERATE 68/100 | HIGH 65/100 | Do nothing |
| 2 | BLESS/USD | 0.015222 | 74.41 | +0.44% | 17.16x | STRONG 77/100 | VERY_HIGH 82/100 | Watch |
| 3 | 2Z/USD | 0.01705 | 65.04 | -1.51% | 0.92x | WEAK 38/100 | VERY_HIGH 84/100 | Do nothing |
| 4 | SKY/USD | 0.04915 | 56.82 | -0.72% | 0.51x | WEAK 28/100 | EXTREME 87/100 | Do nothing |
| 5 | DOT/USD | 0.64 | 55.54 | -0.33% | 6.36x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 6 | LUNA/USD | 4.773e-05 | 48.66 | -0.35% | 0.45x | WEAK 29/100 | EXTREME 88/100 | Do nothing |
| 7 | FUN/USD | 0.01169 | 45.75 | +0.09% | 0.65x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 8 | SENT/USD | 0.024473 | 41.04 | -0.12% | 0.69x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 9 | AAVE/USD | 92.38 | 34.07 | -0.08% | 0.76x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | ATOM/USD | 1.1802 | 30.17 | -0.68% | 0.57x | WEAK 15/100 | EXTREME 87/100 | Do nothing |
| 11 | CC/USD | 0.07455 | 28.56 | -0.31% | 0.43x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | DRV/USD | 0.3735 | 28.45 | -0.21% | 0.26x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ME/USD | 0.0334 | 66.36 | +0.09% | 1.08x | 2439 | WEAK 43/100 | EXTREME 96/100 | Do nothing |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
