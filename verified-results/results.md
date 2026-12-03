# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T03:00:43.664213+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47023467381
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** b99d04aa06760d59dcde5a3b61cd9eb41c1d5394 (atomic ledger/results publication)
**Ledger generation:** 2809 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.17 | 67.990 | 60.087 | +0.91% | -0.03% | 1.81x | 2.5 | 2026-12-03T03:00:34.859965+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 2 | BILL/USD | 0.005805 | 58.746 | 44.780 | +2.04% | +2.99% | 0.90x | 12.1 | 2026-12-03T03:00:34.859965+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | XBT/USD | 59235.5 | 56.449 | 59.387 | +0.63% | -0.07% | 0.74x | 0.0 | 2026-12-03T03:00:34.859965+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | SOL/USD | 70.88 | 54.808 | 58.267 | +0.57% | -0.18% | 0.75x | 1.4 | 2026-12-03T03:00:34.859965+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | ETH/USD | 1657.78 | 54.210 | 59.978 | +0.75% | -0.11% | 0.48x | 0.6 | 2026-12-03T03:00:34.859965+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 779.41 | 54.044 | 61.372 | +1.23% | +0.10% | 0.22x | 4.5 | 2026-12-03T03:00:34.859965+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | AVAX/USD | 6.401 | 48.347 | 35.418 | +0.39% | -0.02% | 2.30x | 3.1 | 2026-12-03T03:00:34.859965+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 8 | XMR/USD | 390.74 | 45.809 | 53.751 | +0.55% | -0.08% | 0.25x | 10.2 | 2026-12-03T03:00:34.859965+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | SUI/USD | 0.6632 | 43.281 | 53.574 | +0.76% | -0.38% | 0.16x | 1.5 | 2026-12-03T03:00:34.859965+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ADA/USD | 0.144651 | 43.263 | 48.879 | +0.72% | -0.04% | 0.46x | 7.1 | 2026-12-03T03:00:34.859965+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XAUT/USD | 3662.9 | 39.031 | 37.834 | +0.85% | +0.14% | 1.05x | 0.3 | 2026-12-03T03:00:34.859965+00:00 | Not calibrated | MODERATE 45/100 | HIGH 67/100 | Watch | WATCH |
| 12 | LINK/USD | 8.87971 | 37.386 | 43.336 | +0.40% | -0.01% | 0.41x | 4.1 | 2026-12-03T03:00:34.859965+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 61.372 | 779.41 | +0.10% | 0.22x |
| 2 | NEAR/USD | 60.087 | 3.17 | -0.03% | 1.81x |
| 3 | ETH/USD | 59.978 | 1657.78 | -0.11% | 0.48x |
| 4 | XBT/USD | 59.387 | 59235.5 | -0.07% | 0.74x |
| 5 | SOL/USD | 58.267 | 70.88 | -0.18% | 0.75x |
| 6 | XMR/USD | 53.751 | 390.74 | -0.08% | 0.25x |
| 7 | SUI/USD | 53.574 | 0.6632 | -0.38% | 0.16x |
| 8 | ADA/USD | 48.879 | 0.144651 | -0.04% | 0.46x |
| 9 | BILL/USD | 44.780 | 0.005805 | +2.99% | 0.90x |
| 10 | LINK/USD | 43.336 | 8.87971 | -0.01% | 0.41x |
| 11 | XAUT/USD | 37.834 | 3662.9 | +0.14% | 1.05x |
| 12 | AVAX/USD | 35.418 | 6.401 | -0.02% | 2.30x |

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

- Persisted scans: 2809; predictions: 25749; observations: 1703579.
- Matured sampled outcomes across 1/6/24/48h: 71608; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 366 (sampled only; not a success-rate estimate).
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

**Writer:** 47023467381 · **Generation:** 2809 · **Legacy run:** 47023467381
**Main quote time:** 2026-12-03T03:00:43.664213+00:00 · **Legacy report time:** 2026-12-03T03:01:42.901533+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.17 | 67.99 | -0.03% | 1.81x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 2 | BILL/USD | 0.005805 | 58.75 | +2.99% | 0.90x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 3 | XBT/USD | 59235.5 | 56.45 | -0.07% | 0.74x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | SOL/USD | 70.88 | 54.81 | -0.18% | 0.75x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | ETH/USD | 1657.78 | 54.21 | -0.11% | 0.48x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ZEC/USD | 779.41 | 54.04 | +0.10% | 0.22x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | AVAX/USD | 6.401 | 48.35 | -0.02% | 2.30x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 8 | XMR/USD | 390.74 | 45.81 | -0.08% | 0.25x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | SUI/USD | 0.6632 | 43.28 | -0.38% | 0.16x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ADA/USD | 0.144651 | 43.26 | -0.04% | 0.46x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XAUT/USD | 3662.9 | 39.03 | +0.14% | 1.05x | MODERATE 45/100 | HIGH 67/100 | Watch |
| 12 | LINK/USD | 8.87971 | 37.39 | -0.01% | 0.41x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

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
