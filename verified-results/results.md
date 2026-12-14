# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T00:55:59.224435+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49187567717
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 53a730996ecfea1cd8eda5f8459ad798d2c2e00a (atomic ledger/results publication)
**Ledger generation:** 4056 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.78852 | 59.957 | 57.940 | +0.45% | +0.17% | 1.12x | 0.4 | 2026-12-14T00:55:50.775732+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XBT/USD | 47728.6 | 57.699 | 57.285 | +0.33% | +0.20% | 0.94x | 0.1 | 2026-12-14T00:55:50.775732+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1476.41 | 56.215 | 58.430 | +0.49% | +0.21% | 0.67x | 0.1 | 2026-12-14T00:55:50.775732+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | LINK/USD | 7.23956 | 55.278 | 39.206 | +0.44% | +0.21% | 6.15x | 0.2 | 2026-12-14T00:55:50.775732+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 5 | QNT/USD | 119.75 | 52.438 | 36.978 | +0.34% | +0.09% | 2.82x | 5.9 | 2026-12-14T00:55:50.775732+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZEC/USD | 723.36 | 51.702 | 55.136 | +0.26% | +0.17% | 0.57x | 3.3 | 2026-12-14T00:55:50.775732+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 57.62 | 51.543 | 55.580 | +0.33% | +0.28% | 0.46x | 3.5 | 2026-12-14T00:55:50.775732+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.644e-06 | 47.942 | 38.373 | +0.69% | +0.08% | 1.92x | 5.5 | 2026-12-14T00:55:50.775732+00:00 | Not calibrated | MODERATE 59/100 | HIGH 60/100 | Watch | WATCH |
| 9 | UNI/USD | 3.9744 | 40.803 | 45.242 | +0.47% | +0.08% | 0.52x | 4.5 | 2026-12-14T00:55:50.775732+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | BNB/USD | 450.72 | 37.274 | 43.619 | +0.37% | +0.12% | 0.31x | 2.0 | 2026-12-14T00:55:50.775732+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | CC/USD | 0.07037 | 29.663 | 32.161 | +0.34% | -0.27% | 0.88x | 8.5 | 2026-12-14T00:55:50.775732+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | ENA/USD | 0.1014 | 28.750 | 36.072 | +0.70% | +0.10% | 0.22x | 9.9 | 2026-12-14T00:55:50.775732+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 58.430 | 1476.41 | +0.21% | 0.67x |
| 2 | XRP/USD | 57.940 | 0.78852 | +0.17% | 1.12x |
| 3 | XBT/USD | 57.285 | 47728.6 | +0.20% | 0.94x |
| 4 | SOL/USD | 55.580 | 57.62 | +0.28% | 0.46x |
| 5 | ZEC/USD | 55.136 | 723.36 | +0.17% | 0.57x |
| 6 | UNI/USD | 45.242 | 3.9744 | +0.08% | 0.52x |
| 7 | BNB/USD | 43.619 | 450.72 | +0.12% | 0.31x |
| 8 | LINK/USD | 39.206 | 7.23956 | +0.21% | 6.15x |
| 9 | PEPE/USD | 38.373 | 3.644e-06 | +0.08% | 1.92x |
| 10 | QNT/USD | 36.978 | 119.75 | +0.09% | 2.82x |
| 11 | ENA/USD | 36.072 | 0.1014 | +0.10% | 0.22x |
| 12 | CC/USD | 32.161 | 0.07037 | -0.27% | 0.88x |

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

- Persisted scans: 4056; predictions: 38886; observations: 2454068.
- Matured sampled outcomes across 1/6/24/48h: 114838; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 974 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49187567717 · **Generation:** 4056 · **Legacy run:** 49187567717
**Main quote time:** 2026-12-14T00:55:59.224435+00:00 · **Legacy report time:** 2026-12-14T00:56:45.039512+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.78852 | 59.96 | +0.17% | 1.12x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD | 47728.6 | 57.70 | +0.20% | 0.94x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD | 1476.41 | 56.21 | +0.21% | 0.67x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 4 | LINK/USD ⭐ | 7.23956 | 55.28 | +0.21% | 6.15x | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 5 | QNT/USD | 119.75 | 52.44 | +0.09% | 2.82x | STRONG 71/100 | HIGH 55/100 | Watch |
| 6 | ZEC/USD | 723.36 | 51.70 | +0.17% | 0.57x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 57.62 | 51.54 | +0.28% | 0.46x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | PEPE/USD ⭐ | 3.644e-06 | 47.94 | +0.08% | 1.92x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 9 | UNI/USD | 3.9744 | 40.80 | +0.08% | 0.52x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 10 | BNB/USD | 450.72 | 37.27 | +0.12% | 0.31x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 11 | CC/USD | 0.07037 | 29.66 | -0.27% | 0.88x | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | ENA/USD | 0.1014 | 28.75 | +0.10% | 0.22x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.78808 | 55.64 | +0.17% | 1.12x | 14911 | MODERATE 63/100 | HIGH 62/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.644e-06 | 45.80 | +0.08% | 1.92x | 2439 | MODERATE 68/100 | HIGH 60/100 | Watch |
| 3 | LINK/USD ⭐ | 7.2406 | 42.68 | +0.21% | 6.15x | 2488 | STRONG 86/100 | HIGH 60/100 | Consider small entry |
| 4 | DGAI/USD | 0.8509 | 35.80 | +0.56% | 1.06x | 34612 | WEAK 38/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** XRP/USD, LINK/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
