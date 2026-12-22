# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T06:44:13.430376+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50992356142
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 562b96f0de000ecbfe6d8d1dd8f044905c5b1133 (atomic ledger/results publication)
**Ledger generation:** 4982 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.08238 | 68.497 | 51.245 | +2.64% | +0.45% | 2.93x | 7.3 | 2026-12-22T06:44:06.154598+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 2 | ENSO/USD | 0.3428 | 64.532 | 75.193 | +6.53% | -0.87% | 0.37x | 2.9 | 2026-12-22T06:44:06.154598+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |
| 3 | ONDO/USD | 0.14996 | 61.301 | 60.492 | +1.54% | -0.20% | 1.18x | 10.6 | 2026-12-22T06:44:06.154598+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | DCR/USD | 7.423 | 54.645 | 39.510 | +1.68% | +0.03% | 3.40x | 8.1 | 2026-12-22T06:44:06.154598+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.73449 | 50.451 | 51.317 | +4.26% | -0.31% | 1.07x | 44.3 | 2026-12-22T06:44:06.154598+00:00 | Not calibrated | WEAK 20/100 | EXTREME 90/100 | Do nothing | WATCH |
| 6 | FET/USD | 0.0803 | 33.845 | 34.263 | +1.65% | +0.00% | 0.96x | 24.9 | 2026-12-22T06:44:06.154598+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | BCH/USD | 178.26 | 30.953 | 41.677 | +1.03% | -0.37% | 0.11x | 6.2 | 2026-12-22T06:44:06.154598+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.096289 | 29.819 | 27.685 | +0.82% | +0.32% | 1.05x | 19.4 | 2026-12-22T06:44:06.154598+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | WLD/USD | 0.2403 | 28.619 | 35.093 | +0.50% | -0.42% | 0.56x | 8.3 | 2026-12-22T06:44:06.154598+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | GRASS/USD | 0.2998 | 27.517 | 38.705 | +2.15% | -1.63% | 0.70x | 16.7 | 2026-12-22T06:44:06.154598+00:00 | Not calibrated | WEAK 14/100 | EXTREME 91/100 | Do nothing | WATCH |
| 11 | PROS/USD | 0.672 | 19.113 | 25.038 | +0.92% | -0.31% | 0.56x | 25.4 | 2026-12-22T06:44:06.154598+00:00 | Not calibrated | WEAK 5/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 75.193 | 0.3428 | -0.87% | 0.37x |
| 2 | ONDO/USD | 60.492 | 0.14996 | -0.20% | 1.18x |
| 3 | DGAI/USD | 51.317 | 0.73449 | -0.31% | 1.07x |
| 4 | CC/USD | 51.245 | 0.08238 | +0.45% | 2.93x |
| 5 | BCH/USD | 41.677 | 178.26 | -0.37% | 0.11x |
| 6 | DCR/USD | 39.510 | 7.423 | +0.03% | 3.40x |
| 7 | GRASS/USD | 38.705 | 0.2998 | -1.63% | 0.70x |
| 8 | WLD/USD | 35.093 | 0.2403 | -0.42% | 0.56x |
| 9 | FET/USD | 34.263 | 0.0803 | +0.00% | 0.96x |
| 10 | CAP/USD | 27.685 | 0.096289 | +0.32% | 1.05x |
| 11 | PROS/USD | 25.038 | 0.672 | -0.31% | 0.56x |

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

- Persisted scans: 4982; predictions: 48476; observations: 3010242.
- Matured sampled outcomes across 1/6/24/48h: 142226; gap abstentions: 48656. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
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

**Writer:** 50992356142 · **Generation:** 4982 · **Legacy run:** 50992356142
**Main quote time:** 2026-12-22T06:44:13.430376+00:00 · **Legacy report time:** 2026-12-22T06:45:01.495577+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08238 | 68.50 | +0.45% | 2.93x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 2 | ENSO/USD | 0.3428 | 64.53 | -0.87% | 0.37x | WEAK 37/100 | EXTREME 88/100 | Do nothing |
| 3 | ONDO/USD | 0.14996 | 61.30 | -0.20% | 1.18x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 4 | DCR/USD | 7.423 | 54.64 | +0.03% | 3.40x | STRONG 72/100 | HIGH 60/100 | Watch |
| 5 | DGAI/USD | 0.73449 | 50.45 | -0.31% | 1.07x | WEAK 20/100 | EXTREME 90/100 | Do nothing |
| 6 | FET/USD | 0.0803 | 33.84 | +0.00% | 0.96x | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | BCH/USD | 178.26 | 30.95 | -0.37% | 0.11x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | CAP/USD | 0.096289 | 29.82 | +0.32% | 1.05x | MODERATE 45/100 | VERY_HIGH 80/100 | Watch |
| 9 | WLD/USD | 0.2403 | 28.62 | -0.42% | 0.56x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | GRASS/USD | 0.2998 | 27.52 | -1.63% | 0.70x | WEAK 14/100 | EXTREME 91/100 | Do nothing |
| 11 | PROS/USD | 0.672 | 19.11 | -0.31% | 0.56x | WEAK 5/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08238 | 67.04 | +0.45% | 2.93x | 5122 | STRONG 99/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
