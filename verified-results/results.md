# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T12:09:51.876524+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46415109463
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** b6c8c103a09d899ea5445ef7505b67a4a713a75f (atomic ledger/results publication)
**Ledger generation:** 2442 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.07899 | 64.639 | 62.879 | +9.31% | -1.57% | 1.96x | 34.4 | 2026-11-30T12:09:43.072689+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 2 | ZEC/USD | 758.82 | 62.906 | 61.322 | +1.12% | -1.19% | 1.76x | 3.0 | 2026-11-30T12:09:43.072689+00:00 | Not calibrated | MODERATE 51/100 | HIGH 65/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04894 | 54.815 | 62.927 | +4.46% | -0.63% | 0.50x | 4.1 | 2026-11-30T12:09:43.072689+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 4 | XDG/USD | 0.0577449 | 51.749 | 58.273 | +0.54% | -0.55% | 0.62x | 1.0 | 2026-11-30T12:09:43.072689+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | SYRUP/USD | 0.07169 | 44.876 | 48.865 | +4.34% | +0.52% | 0.34x | 25.1 | 2026-11-30T12:09:43.072689+00:00 | Not calibrated | WEAK 42/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | ICP/USD | 1.937 | 41.294 | 37.140 | +0.99% | -0.31% | 1.57x | 5.1 | 2026-11-30T12:09:43.072689+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 7 | DOT/USD | 0.6385 | 38.691 | 39.671 | +1.24% | -0.27% | 1.03x | 3.1 | 2026-11-30T12:09:43.072689+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | SHIB/USD | 3.637e-06 | 33.100 | 38.666 | +1.34% | -0.30% | 0.59x | 8.3 | 2026-11-30T12:09:43.072689+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | SENT/USD | 0.023957 | 28.441 | 33.460 | +0.42% | +0.24% | 0.38x | 0.4 | 2026-11-30T12:09:43.072689+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | ME/USD | 0.0323 | 12.137 | 17.650 | +0.31% | -0.31% | 0.60x | 30.9 | 2026-11-30T12:09:43.072689+00:00 | Not calibrated | WEAK 1/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SKY/USD | 62.927 | 0.04894 | -0.63% | 0.50x |
| 2 | USELESS/USD | 62.879 | 0.07899 | -1.57% | 1.96x |
| 3 | ZEC/USD | 61.322 | 758.82 | -1.19% | 1.76x |
| 4 | XDG/USD | 58.273 | 0.0577449 | -0.55% | 0.62x |
| 5 | SYRUP/USD | 48.865 | 0.07169 | +0.52% | 0.34x |
| 6 | DOT/USD | 39.671 | 0.6385 | -0.27% | 1.03x |
| 7 | SHIB/USD | 38.666 | 3.637e-06 | -0.30% | 0.59x |
| 8 | ICP/USD | 37.140 | 1.937 | -0.31% | 1.57x |
| 9 | SENT/USD | 33.460 | 0.023957 | +0.24% | 0.38x |
| 10 | ME/USD | 17.650 | 0.0323 | -0.31% | 0.60x |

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

- Persisted scans: 2442; predictions: 21647; observations: 1479584.
- Matured sampled outcomes across 1/6/24/48h: 55882; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46415109463 · **Generation:** 2442 · **Legacy run:** 46415109463
**Main quote time:** 2026-11-30T12:09:51.876524+00:00 · **Legacy report time:** 2026-11-30T12:10:39.810357+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.07899 | 64.64 | -1.57% | 1.96x | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing |
| 2 | ZEC/USD | 758.82 | 62.91 | -1.19% | 1.76x | MODERATE 51/100 | HIGH 65/100 | Watch |
| 3 | SKY/USD | 0.04894 | 54.81 | -0.63% | 0.50x | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing |
| 4 | XDG/USD | 0.0577449 | 51.75 | -0.55% | 0.62x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | SYRUP/USD | 0.07169 | 44.88 | +0.52% | 0.34x | WEAK 42/100 | EXTREME 94/100 | Do nothing |
| 6 | ICP/USD | 1.937 | 41.29 | -0.31% | 1.57x | WEAK 41/100 | HIGH 66/100 | Watch |
| 7 | DOT/USD | 0.6385 | 38.69 | -0.27% | 1.03x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | SHIB/USD | 3.637e-06 | 33.10 | -0.30% | 0.59x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | SENT/USD | 0.023957 | 28.44 | +0.24% | 0.38x | WEAK 44/100 | VERY_HIGH 82/100 | Watch |
| 10 | ME/USD | 0.0323 | 12.14 | -0.31% | 0.60x | WEAK 1/100 | EXTREME 100/100 | Do nothing |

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
