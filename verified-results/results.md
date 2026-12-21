# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T21:37:49.616327+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50904511533
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 858ef66a6bda3a75bd7f5d99d3ca3dc019a9ae0c (atomic ledger/results publication)
**Ledger generation:** 4928 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.0086 | 66.664 | 70.148 | +7.23% | +0.58% | 0.36x | 11.6 | 2026-12-21T21:37:46.122245+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | AUD/USD | 0.64881 | 38.982 | 43.614 | +0.38% | -0.02% | 0.55x | 0.6 | 2026-12-21T21:37:46.122245+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | CC/USD | 0.07784 | 38.917 | 46.141 | +2.27% | +0.04% | 0.26x | 6.4 | 2026-12-21T21:37:46.122245+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | DRIFT/USD | 0.006037 | 38.259 | 34.851 | +2.30% | +0.68% | 1.00x | 24.9 | 2026-12-21T21:37:46.122245+00:00 | Not calibrated | WEAK 39/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.093016 | 36.810 | 40.048 | +1.39% | +0.19% | 0.58x | 1.3 | 2026-12-21T21:37:46.122245+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.148 | 0.0086 | +0.58% | 0.36x |
| 2 | CC/USD | 46.141 | 0.07784 | +0.04% | 0.26x |
| 3 | AUD/USD | 43.614 | 0.64881 | -0.02% | 0.55x |
| 4 | CAP/USD | 40.048 | 0.093016 | +0.19% | 0.58x |
| 5 | DRIFT/USD | 34.851 | 0.006037 | +0.68% | 1.00x |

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

- Persisted scans: 4928; predictions: 48072; observations: 2977629.
- Matured sampled outcomes across 1/6/24/48h: 141482; gap abstentions: 48252. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50904511533 · **Generation:** 4928 · **Legacy run:** 50904511533
**Main quote time:** 2026-12-21T21:37:49.616327+00:00 · **Legacy report time:** 2026-12-21T21:38:35.466508+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.0086 | 66.66 | +0.58% | 0.36x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 2 | AUD/USD | 0.64881 | 38.98 | -0.02% | 0.55x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | CC/USD | 0.07784 | 38.92 | +0.04% | 0.26x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |
| 4 | DRIFT/USD | 0.006037 | 38.26 | +0.68% | 1.00x | WEAK 39/100 | EXTREME 86/100 | Do nothing |
| 5 | CAP/USD | 0.093016 | 36.81 | +0.19% | 0.58x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |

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
