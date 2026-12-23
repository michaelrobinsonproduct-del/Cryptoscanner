# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T21:55:30.036128+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51446226337
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 47a0a696c919cbc07188ea9d59a2fc2e6b785fb8 (atomic ledger/results publication)
**Ledger generation:** 5200 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | JTO/USD | 0.15819 | 88.149 | 75.820 | +7.36% | -0.53% | 3.41x | 3.8 | 2026-12-23T21:55:23.084842+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 2 | VVV/USD | 31.701 | 87.994 | 90.201 | +7.24% | -1.05% | 1.30x | 9.5 | 2026-12-23T21:55:23.084842+00:00 | Not calibrated | MODERATE 64/100 | HIGH 65/100 | Watch | WATCH |
| 3 | VIRTUAL/USD | 0.3074 | 66.129 | 55.006 | +3.96% | -0.78% | 2.80x | 9.8 | 2026-12-23T21:55:23.084842+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.16021 | 62.574 | 53.284 | +2.16% | -0.65% | 2.25x | 5.6 | 2026-12-23T21:55:23.084842+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | MON/USD | 0.00838 | 61.678 | 60.814 | +4.88% | +0.60% | 0.79x | 23.9 | 2026-12-23T21:55:23.084842+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002698 | 56.295 | 59.715 | +2.70% | -0.18% | 0.75x | 3.7 | 2026-12-23T21:55:23.084842+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | ENA/USD | 0.1252 | 49.873 | 58.604 | +2.96% | -0.08% | 0.17x | 16.0 | 2026-12-23T21:55:23.084842+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | TAO/USD | 167.7391 | 47.700 | 53.630 | +0.25% | +0.05% | 0.38x | 6.3 | 2026-12-23T21:55:23.084842+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRX/USD | 0.283938 | 39.667 | 41.924 | +0.34% | +0.05% | 0.75x | 1.4 | 2026-12-23T21:55:23.084842+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XPL/USD | 0.02495 | 37.587 | 47.166 | +3.10% | -0.20% | 0.14x | 12.0 | 2026-12-23T21:55:23.084842+00:00 | Not calibrated | WEAK 19/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 90.201 | 31.701 | -1.05% | 1.30x |
| 2 | JTO/USD | 75.820 | 0.15819 | -0.53% | 3.41x |
| 3 | MON/USD | 60.814 | 0.00838 | +0.60% | 0.79x |
| 4 | PUMP/USD | 59.715 | 0.002698 | -0.18% | 0.75x |
| 5 | ENA/USD | 58.604 | 0.1252 | -0.08% | 0.17x |
| 6 | VIRTUAL/USD | 55.006 | 0.3074 | -0.78% | 2.80x |
| 7 | TAO/USD | 53.630 | 167.7391 | +0.05% | 0.38x |
| 8 | ONDO/USD | 53.284 | 0.16021 | -0.65% | 2.25x |
| 9 | XPL/USD | 47.166 | 0.02495 | -0.20% | 0.14x |
| 10 | TRX/USD | 41.924 | 0.283938 | +0.05% | 0.75x |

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

- Persisted scans: 5200; predictions: 50241; observations: 3140452.
- Matured sampled outcomes across 1/6/24/48h: 148165; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1073 (sampled only; not a success-rate estimate).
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

**Writer:** 51446226337 · **Generation:** 5200 · **Legacy run:** 51446226337
**Main quote time:** 2026-12-23T21:55:30.036128+00:00 · **Legacy report time:** 2026-12-23T21:56:28.741467+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | JTO/USD | 0.15819 | 88.15 | -0.53% | 3.41x | STRONG 74/100 | HIGH 66/100 | Watch |
| 2 | VVV/USD | 31.701 | 87.99 | -1.05% | 1.30x | MODERATE 64/100 | HIGH 65/100 | Watch |
| 3 | VIRTUAL/USD | 0.3074 | 66.13 | -0.78% | 2.80x | MODERATE 63/100 | HIGH 66/100 | Watch |
| 4 | ONDO/USD | 0.16021 | 62.57 | -0.65% | 2.25x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | MON/USD | 0.00838 | 61.68 | +0.60% | 0.79x | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |
| 6 | PUMP/USD | 0.002698 | 56.30 | -0.18% | 0.75x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | ENA/USD | 0.1252 | 49.87 | -0.08% | 0.17x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | TAO/USD | 167.7391 | 47.70 | +0.05% | 0.38x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRX/USD | 0.283938 | 39.67 | +0.05% | 0.75x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 10 | XPL/USD | 0.02495 | 37.59 | -0.20% | 0.14x | WEAK 19/100 | EXTREME 94/100 | Do nothing |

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
